"""Compare two complete vault scans for a reader following a changed reference.

The checker supplies each relationship and its location. The comparison keeps
duplicates and ignores line shifts. No comparison authorises a repair or
converts a failed check into a pass.
"""

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from hashlib import sha256


@dataclass(frozen=True, order=True)
class Finding:
    path: str
    line: int
    code: str
    message: str
    candidates: tuple[str, ...] = ()
    target: str = ""
    review: bool = False
    column: int = 1
    role: str = ""
    passage: str = ""


def report(policy, findings):
    """Keep declared coverage with the findings so a smaller scan cannot look like a fix."""
    scope = {name: sorted(map(str, getattr(policy, name))) for name in (
        "roots", "vaults", "public_roots", "site_roots", "working_areas", "original_names",
        "protected", "templates", "graphs", "hooks", "retired_commands", "build_roots")}
    for name in ("generated_ids", "evidence", "source_homes", "nodes", "task_ends"):
        scope[name] = sorted([str(k), str(v)] for k, v in getattr(policy, name).items())
    scope.update(standard=str(policy.topic_standard), limit=policy.build_limit,
                 executable=str(policy.pale_executable), topics=list(policy.topic_roots),
                 problems=list(policy.problems))
    return {"scope": scope, "findings": [asdict(f) for f in findings],
            "complete": not any(f.code in {"read-error", "build-read-error", "evidence-error",
                                          "move-search-error", "scope-error", "graph-error",
                                          "frontmatter", "publication-header"} for f in findings),
            "raw_exit": int(any(not f.review for f in findings))}


def record_readers(rows, policy, pages, links, local_target):
    """Remember who relied on a page, even when its address and heading survive."""
    digests = {p: sha256(text.encode()).hexdigest() for p, text in pages.items()
               if policy.role(p) in ("private", "repository", "site", "public")}
    for source in digests:
        if policy.role(source) not in ("private", "repository"):
            continue
        text = pages[source]
        lines = text.splitlines()
        for link in links.get(source, ()):
            target = local_target(source, link)
            if target and target[0] in digests and target[0] != source:
                rows.append(dict(path=str(source), line=link.line, target=str(target[0]),
                                 fragment=target[1], digest=digests[target[0]],
                                 column=link.start - text.rfind("\n", 0, link.start),
                                 passage=lines[link.line - 1].strip()))


def affected_readers(before, after):
    """A changed page warrants rereading each referring passage, including a lost one."""
    def group(rows):
        grouped = defaultdict(list)
        for row in rows:
            key = row["path"], row["target"], row["fragment"]
            grouped[key].append(row)
        return grouped

    old, new = group(before), group(after)
    changed = []
    for key in sorted(old.keys() | new.keys()):
        def content(rows):
            return [(row["digest"], row["passage"]) for row in rows]
        if content(old[key]) != content(new[key]):
            changed.append({"before": old[key], "after": new[key]})
    return changed


def compare(before, after):
    """Pair occurrences by directed relationship, preferring the unchanged passage."""
    def group(scan):
        grouped = defaultdict(list)
        for row in scan["findings"]:
            key = tuple(row[k] for k in ("path", "role", "code", "target", "review"))
            grouped[key].append(row)
        return grouped

    try:
        old, new = group(before), group(after)
        affected = affected_readers(before.get("readers", []), after.get("readers", []))
        same = before["scope"] == after["scope"]
        complete = same and before["complete"] is True and after["complete"] is True
    except (TypeError, KeyError, AttributeError, ValueError) as error:
        raise ValueError("Supply a complete JSON check report for comparison.") from error
    result = {k: [] for k in ("introduced", "resolved", "persisting", "unverified")}
    for key in sorted(old.keys() | new.keys()):
        earlier = defaultdict(list)
        for row in reversed(old[key]):
            earlier[row.get("passage")].append(row)
        unmatched = []
        for row in new[key]:
            matches = earlier.get(row.get("passage"))
            if matches:
                result["persisting"].append({"before": matches.pop(), "after": row})
            else:
                unmatched.append(row)
        remaining = [row for matches in earlier.values() for row in reversed(matches)]
        for previous, current in zip(remaining, unmatched):
            result["persisting"].append({"before": previous, "after": current})
        for row in remaining[len(unmatched):]:
            result["resolved" if complete else "unverified"].append({"before": row})
        for row in unmatched[len(remaining):]:
            result["introduced" if complete else "unverified"].append({"after": row})
    return {"comparable": complete, "same_scope": same, "reread": affected, **result}


def summarize(scan):
    """Give each source its own result, including work and recovery questions."""
    counts = Counter((r["role"], r["review"]) for r in scan["findings"])
    for role in sorted({key[0] for key in counts}):
        print(f'{role}: {counts[role, False]} errors, {counts[role, True]} reviews')
    print(f'Full check exit {scan["raw_exit"]}.')
    if "comparison" in scan:
        delta = scan["comparison"]
        if not delta["comparable"]:
            print("Coverage differs or a scan is incomplete. Unmatched findings are unverified.")
        for change in delta["reread"]:
            for row in change["after"] or change["before"]:
                print(f'Reread {row["path"]}:{row["line"]} → {row["target"]} {row["passage"]}')
        for state in ("introduced", "resolved", "unverified", "persisting"):
            print(f"{state}: {len(delta[state])}")
            if state == "persisting":
                continue
            for pair in delta[state]:
                row = pair.get("after", pair.get("before"))
                print(f'{row["path"]}:{row["line"]}:{row["column"]}: {row["code"]} '
                      f'{row["target"]} {row["message"]} {row["passage"]}')
