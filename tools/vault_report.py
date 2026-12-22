"""Compare two complete vault scans for a reader following a changed reference.

The checker supplies each relationship and its location. The comparison keeps
duplicates and ignores line shifts. No comparison authorises a repair or
converts a failed check into a pass.
"""

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from pathlib import Path


# Change this when a check or comparison changes what a finding means.
RULE_VERSION = "vault-check/5"
INCOMPLETE = frozenset({"read-error", "build-read-error", "evidence-error", "move-search-error",
                        "scope-error", "graph-error", "frontmatter", "publication-header"})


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
    withheld: bool = False


def target_key(target):
    """Keep a reference comparable when another link on its line requires redaction."""
    return sha256(target.encode()).hexdigest() if target else ""


def _integrity(scan):
    """Detect accidental changes to the scan, independently of any later comparison."""
    digest = sha256()
    encoder = json.JSONEncoder(sort_keys=True, separators=(",", ":"), allow_nan=False)
    fields = ("rule_version", "scope", "coverage", "complete", "raw_exit",
              "readers_complete", "readers", "findings")
    for chunk in encoder.iterencode({name: scan[name] for name in fields}):
        digest.update(chunk.encode())
    return digest.hexdigest()


def report(policy, findings, readers=None, *, suggest_moves=True):
    """Keep the raw check independent of whether a comparison is possible.

    An empty list means the reader scan found no relationships. A caller
    asking only for a summary can omit the reader scan and its checksum.
    """
    scope = {name: sorted(map(str, getattr(policy, name))) for name in (
        "roots", "vaults", "public_roots", "site_roots", "working_areas", "original_names",
        "protected", "templates", "graphs", "hooks", "retired_commands", "build_roots")}
    for name in ("generated_ids", "evidence", "source_homes", "nodes", "task_ends"):
        scope[name] = sorted([str(k), str(v)] for k, v in getattr(policy, name).items())
    scope.update(standard=str(policy.topic_standard), limit=policy.build_limit,
                 executable=str(policy.pale_executable), topics=list(policy.topic_roots),
                 problems=list(policy.problems), suggest_moves=suggest_moves,
                 review_scope=json.loads(json.dumps(policy.review_scope)))
    rows = [asdict(f) for f in findings]
    complete = not any(row["code"] in INCOMPLETE for row in rows)
    scan = {"rule_version": RULE_VERSION, "scope": scope, "coverage": sorted(policy.coverage),
            "findings": rows, "complete": complete, "raw_exit": int(any(not row["review"] for row in rows)),
            "readers_complete": complete and readers is not None,
            "readers": list(readers) if readers is not None else []}
    scan["integrity"] = _integrity(scan) if readers is not None else None
    return scan


def record_readers(rows, policy, pages, links, local_target, withheld):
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
                hidden = policy.retained(source) or (source, link.line) in withheld
                passage = lines[link.line - 1].strip()
                rows.append(dict(path=str(source), line=link.line, target=str(target[0]),
                                 fragment=target_key(target[1]) if hidden else target[1], withheld=hidden,
                                 digest=digests[target[0]],
                                 column=link.start - text.rfind("\n", 0, link.start),
                                 passage="" if hidden else passage,
                                 fingerprint=sha256(passage.encode()).hexdigest()))


def affected_readers(before, after):
    """A changed page warrants rereading each referring passage, including a lost one."""
    def group(rows):
        grouped = defaultdict(list)
        for row in rows:
            fragment = row["fragment"] if row["withheld"] else target_key(row["fragment"])
            key = row["path"], row["target"], fragment
            grouped[key].append(row)
        return grouped

    old, new = group(before), group(after)
    changed = []
    for key in sorted(old.keys() | new.keys()):
        def content(rows):
            return [(row["digest"], row["fingerprint"]) for row in rows]
        if content(old[key]) != content(new[key]):
            changed.append({"before": old[key], "after": new[key]})
    return changed


def _hidden_files(observed, other):
    """A skipped symlink matters if the other scan actually covered its path."""
    skipped = {Path(row["path"]) for row in other["findings"] if row["code"] == "skipped-link"}
    if skipped:
        for name in set(observed["coverage"]).difference(other["coverage"]):
            path = Path(name)
            if path in skipped or any(parent in skipped for parent in path.parents):
                yield name


def _comparison_gaps(scan, label):
    if scan.get("complete") is not True:
        yield f"{label} check was incomplete."
    elif scan.get("rule_version") != RULE_VERSION:
        yield f"{label} report has a different or missing rule version."
    elif scan.get("readers_complete") is not True or not isinstance(scan.get("readers"), list):
        yield f"{label} report lacks a complete reader scan."
    elif not isinstance(scan.get("coverage"), list):
        yield f"{label} report lacks the file inventory."
    elif "raw_exit" not in scan or not scan.get("integrity") or scan["integrity"] != _integrity(scan):
        yield f"{label} report failed its integrity check."


def compare(before, after):
    """Pair occurrences by directed relationship, preferring the unchanged passage.

    Unmatched occurrences need comparable scans. The comparison has its own
    exit status so a coverage gap cannot change either raw result.
    """
    def group(scan):
        grouped = defaultdict(list)
        for row in scan["findings"]:
            key = tuple(row[k] for k in ("path", "role", "code", "target", "review"))
            if not all(isinstance(part, str) for part in key[:-1]) or not isinstance(key[-1], bool):
                raise ValueError("Invalid finding identity.")
            if not isinstance(row.get("passage"), str):
                raise ValueError("Invalid referring passage.")
            if not row.get("withheld", False):
                key = (*key[:3], target_key(row["target"]), key[4])
            grouped[key].append(row)
        return grouped

    try:
        old, new = group(before), group(after)
        same = before["scope"] == after["scope"]
        reasons = [*_comparison_gaps(before, "Earlier"), *_comparison_gaps(after, "Current")]
        if not same:
            reasons.append("The declared scopes or check options differ.")
        lost = []
        if not reasons:
            lost = sorted([*_hidden_files(before, after), *_hidden_files(after, before)])
            if lost:
                unit = "file" if len(lost) == 1 else "files"
                reasons.append(f"Skipped symlinks left {len(lost)} {unit} visible in only one scan.")
        complete = not reasons
        affected = affected_readers(before["readers"], after["readers"]) if complete else []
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
    if not complete:
        # Earlier prose may predate the current disclosure rules.
        for pairs in result.values():
            for pair in pairs:
                if "before" in pair:
                    row = pair["before"]
                    pair["before"] = {k: row[k] for k in ("path", "line", "column", "code", "role", "review")}
                    pair["before"]["message"] = "Review the earlier finding in its original scope."
    return {"comparable": complete, "same_scope": same, "comparison_exit": int(not complete),
            "reasons": reasons, "coverage_lost": lost, "reread": affected, **result}


def _changes(delta):
    print(f'Comparison exit {delta["comparison_exit"]}.')
    for reason in delta["reasons"]:
        print("Comparison error: " + reason)
    print(", ".join(f"{state} {len(delta[state])}" for state in
                    ("introduced", "unverified", "resolved", "persisting")))
    for state in ("introduced", "unverified"):
        for pair in delta[state]:
            for side, row in pair.items():
                if not row["review"]:
                    print(f'{state} {side} {row["path"]}:{row["line"]}:{row["column"]} '
                          f'{row["code"]} {row["message"]}')


def _reread(changes):
    unchanged = Counter()
    example = {}
    for change in changes:
        first = (change["before"] or change["after"])[0]
        target = first["target"]
        if ([r["fingerprint"] for r in change["before"]] ==
                [r["fingerprint"] for r in change["after"]]):
            unchanged[target] += len(change["after"])
            example.setdefault(target, first)
            continue
        hidden = any(row["withheld"] for rows in change.values() for row in rows)
        anchor = "#" + first["fragment"] if first["fragment"] and not hidden else ""
        print(f'Reread {first["path"]} → {target}{anchor}')
        for side in ("before", "after"):
            if not change[side]:
                print(f"  {side}: no reference")
            for row in change[side]:
                passage = row["passage"] or "[see the retained source]"
                print(f'  {side} {row["line"]}:{row["column"]} {passage}')
    if unchanged:
        print("Changed destinations with unchanged referring passages. "
              "Use --json for the full private comparison.")
        for target, count in unchanged.most_common():
            print(f"{count} references → {target}")
            if count == 1:
                row = example[target]
                print(f'  {row["path"]}:{row["line"]}:{row["column"]} {row["passage"]}')


def summarize(scan):
    """Lead with the outcome and errors. Keep a separate reading guide to changed sources."""
    print(f'Full check exit {scan["raw_exit"]}.')
    if "comparison" in scan:
        _changes(scan["comparison"])
    counts = defaultdict(Counter)
    for row in scan["findings"]:
        counts[row["role"], row["review"]][row["code"]] += 1
    for role in sorted({key[0] for key in counts}):
        print(f'{role}: {counts[role, False].total()} errors, {counts[role, True].total()} reviews')
        for review, label in ((False, "errors"), (True, "reviews")):
            reasons = counts[role, review]
            if reasons:
                print(f"  {label}: " + ", ".join(f"{code} {n}" for code, n in sorted(reasons.items())))
    if "comparison" in scan:
        _reread(scan["comparison"]["reread"])
