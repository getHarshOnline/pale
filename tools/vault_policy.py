"""Bind private navigation rules to declared versions, independently of link recovery."""

from collections import defaultdict
from dataclasses import dataclass, replace
from hashlib import file_digest, new, sha256
import json
import os
from pathlib import Path
import re
import stat
import tomllib

from vault_report import Finding


@dataclass(frozen=True)
class Material:
    kind: str
    blob: str
    group: tuple[Path, int]
    entry: Path | None
    missing: str | None


def _child(base, name):
    if not isinstance(name, str) or not name or Path(name).is_absolute() or ".." in Path(name).parts:
        raise ValueError("A declaration must stay under its own directory.")
    return base / name


def _matches(relative, pattern):
    # A star spans one component. A trailing slash selects descendants in the pinned tree.
    parts = Path(pattern).parts
    if len(relative.parts) < len(parts):
        return False
    if not pattern.endswith("/") and len(relative.parts) != len(parts):
        return False
    return all(a == "*" or a == b for a, b in zip(parts, relative.parts))


def _digest(value):
    if not isinstance(value, str) or not re.fullmatch("[0-9a-f]{64}", value):
        raise ValueError("Supply a recorded SHA-256.")
    return value


def load_policy(policy, config, git, read_text, has_symlink):
    """Expand only the tracked Markdown present at the specified local commit.

    A new file next to a retained file receives ordinary checks. Nothing in a
    declaration makes an absent destination recoverable or a file writable.
    """
    root = config.parent
    if root not in policy.vaults or has_symlink(config) or has_symlink(root / ".git"):
        raise ValueError("Place the policy at a declared private vault root with local history.")
    trees = {}
    pending = [config]
    while pending:
        path = pending.pop()
        if str(path) in policy.review_scope or has_symlink(path) or policy.role(path) != "private":
            raise ValueError("Duplicate, linked or non-private review policy.")
        text = read_text(path)
        data = tomllib.loads(text)
        if data.get("version") != 1 or set(data) - {"version", "include", "material", "guard"}:
            raise ValueError("Unknown review policy field or version.")
        policy.review_scope[str(path)] = sha256(text.encode()).hexdigest()
        for name, expected in (("include", str), ("guard", dict), ("material", dict)):
            values = data.get(name, [])
            if not isinstance(values, list) or any(not isinstance(item, expected) for item in values):
                raise ValueError("Expected a list of declarations for " + name)
        for name in data.get("include", []):
            pending.append(_child(path.parent, name))
        for guard in data.get("guard", []):
            if set(guard) != {"file", "sha256"}:
                raise ValueError("A guard requires a private file and its recorded SHA-256.")
            page = _child(path.parent, guard["file"])
            if page in policy.safeguards or policy.role(page) != "private":
                raise ValueError("Duplicate or non-private safeguard.")
            policy.safeguards[page] = _digest(guard["sha256"])
        for index, row in enumerate(data.get("material", [])):
            if not {"role", "revision", "paths"} <= row.keys() or set(row) - {
                    "role", "revision", "paths", "entry", "missing"}:
                raise ValueError("Supply the role, revision and exact selection of retained pages.")
            kind, rev = row["role"], row["revision"]
            if not isinstance(kind, str) or kind not in {"record", "snapshot", "collection", "input", "restricted"}:
                raise ValueError("Unknown private material role.")
            if not isinstance(rev, str) or not re.fullmatch("[0-9a-f]{40}|[0-9a-f]{64}", rev):
                raise ValueError("Use the full local commit identifier.")
            if rev not in trees:
                tree = {}
                for raw in git(root, "ls-tree", "-rz", rev + "^{commit}").split(b"\0"):
                    if not raw:
                        continue
                    meta, name = raw.split(b"\t", 1)
                    mode, _, blob = meta.split()
                    if mode in (b"100644", b"100755") and name.lower().endswith(b".md"):
                        tree[root / os.fsdecode(name)] = blob.decode("ascii")
                trees[rev] = tree
            entry = _child(path.parent, row["entry"]) if "entry" in row else None
            if (kind == "collection") != bool(entry):
                raise ValueError("Only a retained collection requires an entry page.")
            missing = _digest(row["missing"]) if "missing" in row else None
            if missing and kind not in {"record", "snapshot"}:
                raise ValueError("Only historical sources can declare earlier missing destinations.")
            if not isinstance(row["paths"], list) or not row["paths"]:
                raise ValueError("Select at least one tracked source.")
            for pattern in row["paths"]:
                _child(path.parent, pattern)
                selected = [p for p in trees[rev] if path.parent in p.parents
                            and _matches(p.relative_to(path.parent), pattern)]
                if not selected:
                    raise ValueError(f"No historical page matches {pattern}.")
                for p in selected:
                    if (p in policy.materials or p in policy.safeguards or
                            not (policy.role(p) == "private" or
                                 (kind == "snapshot" and policy.role(p) == "original"))):
                        raise ValueError(f"Overlapping declaration or incompatible source: {p}")
                    if entry and entry.parent not in p.parents:
                        raise ValueError("A collection cannot include pages outside its entry directory.")
                    policy.materials[p] = Material(kind, trees[rev][p], (path, index), entry, missing)
            if entry and (entry.name != "README.md" or entry not in policy.materials
                          or policy.materials[entry].group != (path, index)):
                raise ValueError("Select the collection’s own README in the same pinned group.")
    if policy.materials.keys() & policy.safeguards.keys():
        raise ValueError("A guarded file cannot also be a declared page.")


def missing_digest(rows, base):
    """Identify each historical link by source, position and destination, including repeats."""
    keys = sorted((str(Path(row.path).relative_to(base)), row.line, row.column,
                   os.path.relpath(row.target, base)) for row in rows)
    return sha256(json.dumps(keys, ensure_ascii=False).encode()).hexdigest()


def review_material(policy, findings, saved, links, local_target, has_symlink):
    if not policy.review_scope:
        return findings
    output, verified, missing, groups = [], set(), defaultdict(list), {}
    for p, digest in policy.safeguards.items():
        try:
            if has_symlink(p) or not stat.S_ISREG(p.stat().st_mode) or stat.S_IMODE(p.stat().st_mode) != 0o600:
                raise ValueError("Expected an owner-only regular file.")
            with os.fdopen(os.open(p, os.O_RDONLY | os.O_NOFOLLOW), "rb") as source:
                if file_digest(source, "sha256").hexdigest() != digest:
                    raise ValueError("The retained index differs from its recorded bytes.")
            output.append(Finding(str(p), 1, "backup-review",
                                  "Local bytes match. Independent recovery still needs verification.",
                                  review=True, role="custody"))
        except (OSError, ValueError) as exc:
            output.append(Finding(str(p), 1, "evidence-error", str(exc), role="custody"))
    for p, rule in policy.materials.items():
        groups[rule.group] = rule
        if str(p) in policy.coverage and p in saved:
            raw = saved[p].encode()
            algorithm = "sha1" if len(rule.blob) == 40 else "sha256"
            if new(algorithm, b"blob %d\0" % len(raw) + raw).hexdigest() == rule.blob:
                verified.add(p)
                if policy.sealed(p):
                    output.append(Finding(str(p), 1, "sealed-source",
                                          "Retained bytes match. The original links have not been checked.",
                                          role="custody", review=True))
                continue
        output.append(Finding(str(p), 1, "evidence-error", "Versioned page changed, missing or unreadable.",
                              target=rule.blob, role=rule.kind))
    for row in findings:
        rule = policy.materials.get(Path(row.path))
        if rule and row.code == "missing-target":
            missing[rule.group].append(row)
    known = set()
    for group, rule in groups.items():
        if rule.missing:
            if missing_digest(missing[group], group[0].parent) == rule.missing:
                known.add(group)
            else:
                output.append(Finding(str(group[0]), 1, "evidence-error",
                                      "Earlier missing destinations changed. Recheck individual links.",
                                      target=str(group[1])))
    blocked = {Path(r.path) for r in findings if r.code in ("unreachable", "missing-readme", "frontmatter")}
    entries = {m.entry for m in policy.materials.values() if m.entry}
    introductions = set()
    for source, refs in links.items():
        for link in refs:
            target = local_target(source, link)
            rule = policy.materials.get(target[0]) if target else None
            if (rule and rule.entry == target[0] and rule.entry in verified and rule.entry in links
                    and rule.entry not in blocked and source not in policy.materials
                    and source not in blocked and policy.living(source) and rule.entry.parent not in source.parents):
                introductions.add(rule.entry)
    for entry in sorted(entries - introductions):
        output.append(Finding(str(entry), 1, "collection-entry",
                              "Introduce this collection from a reachable page outside the collection."))
    for row in findings:
        p = Path(row.path)
        if p in verified:
            rule = policy.materials[p]
            review = row.review
            if row.code == "unreachable":
                review = rule.kind == "restricted" or (rule.kind == "collection" and
                         rule.entry in introductions and rule.entry != p)
            elif row.code == "parent-route":
                review = rule.kind in {"input", "record", "collection"}
            elif row.code == "missing-target":
                review = rule.group in known
                if review:
                    row = replace(row, message="Historical link. Verify the earlier destination independently.")
            row = replace(row, role=rule.kind, review=review)
        output.append(row)
    return output
