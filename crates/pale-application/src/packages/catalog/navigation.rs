//! Family navigation derived from checked resource relationships.

use std::collections::{BTreeMap, BTreeSet};

use pale_core::records::{ResolvedGoverningContributionV1, SemanticOrderPurposeV1};

use super::*;

/// One generated family index, with the source bytes observed by the reader.
#[derive(Debug, Serialize)]
pub struct CatalogIndex {
    path: String,
    content: String,
    current: Option<String>,
}

impl CatalogIndex {
    /// Confined path relative to the distribution's `packages/` folder.
    #[must_use]
    pub fn path(&self) -> &str {
        &self.path
    }

    /// Index generated from checked declarations.
    #[must_use]
    pub fn content(&self) -> &str {
        &self.content
    }

    /// Source text captured alongside those declarations, if an index exists.
    #[must_use]
    pub fn current(&self) -> Option<&str> {
        self.current.as_deref()
    }

    /// Whether this source index needs regeneration.
    #[must_use]
    pub fn is_stale(&self) -> bool {
        self.current.as_deref() != Some(&self.content)
    }
}

type MethodUse = crate::packages::PackageResourceUse;

pub(super) type Orders = BTreeMap<MethodUse, Vec<Vec<MethodUse>>>;

/// A reasoning order belongs to a use. Reading its guide does not select its role.
pub(super) fn reasoning_orders(
    graph: &AdmittedPackageGraph,
    contributor: &PackageIdV1,
) -> Result<Orders, PackageError> {
    let contributions = graph
        .governing
        .iter()
        .filter(|(reference, _)| &reference.package_id == contributor)
        .map(|(_, contribution)| ResolvedGoverningContributionV1 {
            constraints: Vec::new(),
            obligations: Vec::new(),
            exclusive_authority: Vec::new(),
            narrowing: Vec::new(),
            order: contribution
                .order
                .iter()
                .filter(|edge| edge.purpose == SemanticOrderPurposeV1::Reasoning)
                .cloned()
                .collect(),
        });
    let order = ResolvedGoverningContributionV1::compose(contributions, &BTreeMap::new())?;
    let mut scopes = BTreeMap::<MethodUse, BTreeMap<MethodUse, BTreeSet<MethodUse>>>::new();
    for edge in order.order() {
        let scope = scopes.entry(edge.scope.clone()).or_default();
        scope.entry(edge.before.clone()).or_default();
        scope
            .entry(edge.after.clone())
            .or_default()
            .insert(edge.before.clone());
    }
    let mut result = BTreeMap::new();
    for (scope, mut pending) in scopes {
        // A single chain reads well as a sequence. If several steps are
        // available at once, give only the actual precedence pairs.
        let pairs = pending
            .iter()
            .flat_map(|(after, parents)| {
                parents
                    .iter()
                    .map(move |before| vec![before.clone(), after.clone()])
            })
            .collect::<Vec<_>>();
        let mut chain = Vec::new();
        while !pending.is_empty() {
            let mut ready = pending.iter().filter(|(_, parents)| parents.is_empty());
            let Some((first, _)) = ready.next() else {
                // The order algebra has already rejected cycles.
                break;
            };
            if ready.next().is_some() {
                break;
            }
            let first = first.clone();
            pending.remove(&first);
            for predecessors in pending.values_mut() {
                predecessors.remove(&first);
            }
            chain.push(first);
        }
        result.insert(
            scope,
            if pending.is_empty() {
                vec![chain]
            } else {
                pairs
            },
        );
    }
    Ok(result)
}

impl PackageCatalog {
    pub(super) fn render_indexes(
        &self,
        snapshot: &DistributionSnapshot,
    ) -> Result<Vec<CatalogIndex>, PackageError> {
        self.packages
            .iter()
            .map(|package| {
                let meta = &package.manifest.package;
                let folder = Path::new(&package.directory);
                let path = folder.join("INDEX.md");
                let current = if snapshot.files_under(folder).any(|file| file == path) {
                    Some(snapshot.text(&path)?.to_owned())
                } else {
                    None
                };
                let mut lines = vec![
                    format!("# {}", meta.title),
                    String::new(),
                    format!("Package ID: `{}` · [Manifest](package.toml)", meta.id),
                    String::new(),
                    meta.description.clone(),
                    String::new(),
                    "Find the title or path without `.md`. Read the shared guides and those for your use. An internal guide supports another entry. A workspace selects exported uses.".to_owned(),
                ];
                // A downstream Package can add an order for a role it imports.
                // The upstream archive must still be readable on its own.
                for (scope, steps) in &package.reasoning {
                    if scope.resource.package_id != meta.id {
                        lines.extend([String::new(),format!(
                            "When this Package contributes to the {} {}, follow this reasoning order: {}.",
                            self.reference_link(&scope.resource, folder),use_name(scope.kind),
                            self.order_links(steps,folder)
                        )]);
                    }
                }
                let mut by_page = BTreeMap::<_, Vec<_>>::new();
                for resource in self.resources.iter().filter(|r| r.package == meta.id) {
                    by_page.entry(&resource.id).or_default().push(resource);
                }
                let mut entries = by_page.into_values().collect::<Vec<_>>();
                for uses in &mut entries {
                    uses.sort_by_key(|r| r.kind);
                }
                entries.sort_by_cached_key(|uses| uses[0].title.to_lowercase());
                for (group, name) in [
                    "Guides",
                    "Tasks",
                    "Roles",
                    "Stacks and tools",
                    "Policies and other resources",
                    "Other supporting resources",
                ]
                .into_iter()
                .enumerate()
                {
                    let mut first = true;
                    for uses in &entries {
                        let groups = uses
                            .iter()
                            .filter(|r| r.exposure == PackageResourceExposureV1::Exported)
                            .map(|r| resource_group(r.kind))
                            .collect::<BTreeSet<_>>();
                        let primary = groups.first().copied().unwrap_or(5);
                        if group != primary && !groups.contains(&group) {
                            continue;
                        }
                        if first {
                            lines.extend([String::new(), format!("## {name}"), String::new()]);
                            first = false;
                        }
                        let page = uses[0];
                        if group == primary {
                            self.index_row(uses, folder, &mut lines);
                        } else {
                            // Keep each category browsable without repeating the method.
                            lines.push(format!(
                                "- [{}](#method-{})",
                                link_title(page),
                                page.id
                            ));
                        }
                    }
                }
                let notices = meta
                    .sources
                    .iter()
                    .filter(|source| {
                        source.role == pale_core::records::PackageSourceRoleV1::Documentation
                            && Path::new(source.path.as_str())
                                .file_name()
                                .is_some_and(|name| name == "LICENSE")
                    })
                    .collect::<Vec<_>>();
                if !notices.is_empty() {
                    lines.extend([
                        String::new(),
                        "## Licences that travel with the guides".to_owned(),
                        String::new(),
                    ]);
                    for source in notices {
                        let path = Path::new(source.path.as_str());
                        let parent = path.parent().unwrap_or(Path::new(""));
                        let label = if parent.file_name().is_some_and(|name| name == "attribution")
                        {
                            parent.parent().unwrap_or(parent)
                        } else {
                            parent
                        };
                        lines.push(format!(
                            "- [{}](<{}>)",
                            label.file_name().unwrap_or_default().to_string_lossy(),
                            source.path
                        ));
                    }
                }
                Ok(CatalogIndex {
                    path: path.to_string_lossy().into_owned(),
                    content: lines.join("\n") + "\n",
                    current,
                })
            })
            .collect()
    }

    fn resource(&self, reference: &PackageResourceRefV1) -> &CatalogResource {
        self.resources
            .iter()
            .find(|resource| {
                resource.package == reference.package_id && resource.id == reference.resource_id
            })
            .expect("checked resource reference")
    }

    fn reference_link(&self, reference: &PackageResourceRefV1, origin: &Path) -> String {
        self.resource_link(self.resource(reference), origin)
    }

    fn resource_link(&self, resource: &CatalogResource, origin: &Path) -> String {
        let path = self.source_path(resource).expect("checked source owner");
        format!(
            "[{}](<{}>)",
            link_title(resource),
            relative_path(origin, &path)
        )
    }

    fn index_row(&self, uses: &[&CatalogResource], folder: &Path, lines: &mut Vec<String>) {
        let page = uses[0];
        lines.push(format!(
            "- {} · `{}` <a id=\"method-{}\"></a>",
            self.resource_link(page, folder),
            page.id,
            page.id
        ));
        if let Some(description) = page
            .record
            .get("description")
            .or_else(|| page.record.get("purpose"))
            .and_then(serde_json::Value::as_str)
        {
            lines.push(format!(
                "  {}",
                description.split_whitespace().collect::<Vec<_>>().join(" ")
            ));
        }
        // A single exported guide, task or role is already named by its section.
        let section_names_use = uses.len() == 1
            && page.exposure == PackageResourceExposureV1::Exported
            && resource_group(page.kind) < 3;
        let reading = self.reading_lines(uses, folder);
        for line in reading.into_iter().skip(usize::from(section_names_use)) {
            lines.push(format!("  - {line}"));
        }
    }

    // A guide can also be cited in the body two steps away. Keep that link
    // in the inventory without telling a reader the prerequisite is optional.
    fn inherited_reading<'a>(
        &'a self,
        usage: &'a CatalogResource,
    ) -> BTreeSet<&'a PackageResourceRefV1> {
        let mut pending = usage.read_first.iter().collect::<Vec<_>>();
        let mut seen = BTreeSet::new();
        while let Some(target) = pending.pop() {
            if !seen.insert(target) {
                continue;
            }
            if let Some(guide) = self.resources.iter().find(|r| {
                r.package == target.package_id
                    && r.id == target.resource_id
                    && r.kind == PackageResourceKindV1::Doctrine
            }) {
                pending.extend(&guide.read_first);
            }
        }
        seen
    }

    /// Both source previews and indexes start with the same admitted uses.
    /// Only factor out a common prefix so each reading order stays intact.
    pub(super) fn reading_lines(&self, uses: &[&CatalogResource], origin: &Path) -> Vec<String> {
        let labels = uses
            .iter()
            .map(|usage| {
                let name = use_name(usage.kind);
                if usage.exposure == PackageResourceExposureV1::Internal {
                    format!("{name} (internal)")
                } else {
                    name.to_owned()
                }
            })
            .collect::<Vec<_>>();
        let mut lines = vec![format!("Uses · {}", labels.join(", "))];
        for (label, optional) in [("Read first", false), ("Read as needed", true)] {
            let routes = uses
                .iter()
                .map(|usage| {
                    if !optional {
                        let mut seen = BTreeSet::new();
                        return usage
                            .read_first
                            .iter()
                            .filter(|id| seen.insert(*id))
                            .collect::<Vec<_>>();
                    }
                    // The catalog records all dependencies, including roles on
                    // this page. Only reading belongs in the optional list.
                    let required = self.inherited_reading(usage);
                    usage
                        .related
                        .iter()
                        .filter(|target| {
                            !required.contains(*target)
                                && (target.package_id != usage.package
                                    || target.resource_id != usage.id)
                                && !usage
                                    .companions
                                    .iter()
                                    .any(|other| &other.resource == *target)
                        })
                        .collect()
                })
                .collect::<Vec<_>>();
            let shared = routes[0]
                .iter()
                .enumerate()
                .take_while(|(i, target)| routes.iter().all(|route| route.get(*i) == Some(*target)))
                .count();
            let links = |refs: &[&PackageResourceRefV1]| {
                refs.iter()
                    .map(|target| self.reference_link(target, origin))
                    .collect::<Vec<_>>()
                    .join(", ")
            };
            if shared > 0 {
                lines.push(format!("{label}: {}.", links(&routes[0][..shared])));
            }
            for (name, route) in labels.iter().zip(routes) {
                if route.len() > shared {
                    let rest = links(&route[shared..]);
                    lines.push(if optional {
                        format!("For the {name}, consult {rest} as needed.")
                    } else {
                        format!("For the {name}, first read {rest}.")
                    });
                }
            }
        }
        for usage in uses {
            use PackageResourceKindV1 as Kind;
            for companion in &usage.companions {
                let target = &companion.resource;
                let same_page =
                    target.package_id == usage.package && target.resource_id == usage.id;
                let location = if same_page {
                    "on this page".to_owned()
                } else {
                    format!("from {}", self.reference_link(target, origin))
                };
                lines.push(match (usage.kind, companion.kind) {
                    (Kind::Role, Kind::Stack) => {
                        format!("For this role, follow the specialist reading for the stack {location}.")
                    }
                    (Kind::Operation, Kind::Role) => {
                        format!("The task can call on the role {location}.")
                    }
                    (Kind::Stack, Kind::Doctrine) => {
                        format!("A read-only specialist for this stack uses the guide {location}.")
                    }
                    (kind, parent) if kind == parent => format!(
                        "The {} extends {}.",
                        use_name(kind),
                        self.reference_link(target, origin)
                    ),
                    (kind, other) => format!(
                        "The {} uses the {} {location}.",
                        use_name(kind),
                        use_name(other)
                    ),
                });
            }
        }
        for package in self
            .packages
            .iter()
            .filter(|p| p.manifest.package.id == uses[0].package)
        {
            for (scope, steps) in &package.reasoning {
                if scope.resource.package_id == uses[0].package
                    && scope.resource.resource_id == uses[0].id
                    && uses.iter().any(|r| r.kind == scope.kind)
                {
                    lines.push(format!(
                        "For the {}, follow this reasoning order: {}.",
                        use_name(scope.kind),
                        self.order_links(steps, origin)
                    ));
                }
            }
        }
        lines
    }

    fn order_links(&self, steps: &[Vec<MethodUse>], origin: &Path) -> String {
        steps
            .iter()
            .map(|step| {
                step.iter()
                    .map(|item| {
                        format!(
                            "{} ({})",
                            self.reference_link(&item.resource, origin),
                            use_name(item.kind)
                        )
                    })
                    .collect::<Vec<_>>()
                    .join(" → ")
            })
            .collect::<Vec<_>>()
            .join(" · ")
    }
}

fn link_title(resource: &CatalogResource) -> String {
    resource.title.replace('[', "\\[").replace(']', "\\]")
}

fn use_name(kind: PackageResourceKindV1) -> &'static str {
    use PackageResourceKindV1 as Kind;
    match kind {
        Kind::Doctrine => "guide",
        Kind::Operation => "task",
        Kind::Role => "role",
        Kind::Stack => "stack",
        Kind::PolicyFamily => "policy",
        Kind::ToolRecipe => "tool recipe",
        Kind::GoverningOrder => "governing order",
        Kind::RunMode => "run mode",
        Kind::CapabilityPolicy => "capability policy",
        Kind::OperationArchetype => "task archetype",
        Kind::RoleArchetype => "role archetype",
    }
}

fn resource_group(kind: PackageResourceKindV1) -> usize {
    use PackageResourceKindV1 as Kind;
    match kind {
        Kind::Doctrine => 0,
        Kind::Operation => 1,
        Kind::Role => 2,
        Kind::Stack | Kind::ToolRecipe => 3,
        _ => 4,
    }
}
