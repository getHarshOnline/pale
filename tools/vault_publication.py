"""Check source boundaries and send routed references to the publication reader.

A local file can establish that an authored identity exists. Publication
ownership, routes, generated anchors and retained output require the publisher.
"""

from collections import defaultdict
import re
import tomllib
from urllib.parse import unquote

from vault_report import Finding

REMOTE = re.compile(r'https?://[^\s<>\x60"\]]+', re.I)
MACHINE = re.compile(r'(?<![\w/])(?:file:/{1,3}|/(?:Users|home)/|~[/\\]|[A-Za-z]:[\\/]Users[\\/])', re.I)
REFERENCE = re.compile(r'(?<!\\)\[\[([^\]\n]*)\]\]')


LANDING = (".landing.yaml", ".landing.yml")
MARKDOWN = (".md", ".markdown")


def landing_sections(text):
    """Yield the Markdown in each body with its first offset, line and YAML margin."""
    lines = text.splitlines(keepends=True)
    starts, total = [], 0
    for line in lines:
        starts.append(total)
        total += len(line)
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        field = re.fullmatch(r"( *(?:- +)?)body: *(.*)", line.rstrip("\r\n"))
        if not field:
            continue
        value = field[2]
        marker = re.fullmatch(r"[|>](?:[+-]?[1-9]?|[1-9][+-])(?:[ \t]+#.*)?", value.rstrip())
        if value and not marker:
            yield value, starts[i - 1] + field.start(2), i, 0
            continue
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i == len(lines):
            break
        digit = re.search(r"[1-9]", value.partition("#")[0]) if marker else None
        margin = (len(field[1]) + int(digit[0]) if digit else
                  len(lines[i]) - len(lines[i].lstrip(" ")))
        if margin <= len(field[1]) or not lines[i].startswith(" " * margin):
            continue
        first = i
        while i < len(lines) and (not lines[i].strip() or lines[i].startswith(" " * margin)):
            i += 1
        block = "".join(row[margin:] if row.startswith(" " * margin) else row for row in lines[first:i])
        yield block, starts[first] + margin, first + 1, margin


def landing_offsets(text):
    """Map dedented body lines back to their original source positions."""
    starts = [0] + [m.end() for m in re.finditer("\n", text)]
    for block, offset, line, margin in landing_sections(text):
        positions = [offset] + [starts[i] + margin for i in range(line, line + block.count("\n"))]
        yield block, line, positions


def visible_body(path, text, body, mask_code):
    if not path.name.lower().endswith(LANDING):
        return mask_code(body(text))
    visible = list(re.sub(r"[^\r\n]", " ", text))
    for block, _, positions in landing_offsets(text):
        for start, row in zip(positions, mask_code(block).splitlines()):
            visible[start:start + len(row)] = row
    return "".join(visible)


def landing_markdown(text):
    """Include component headings alongside Markdown headings, in source order."""
    blocks = list(landing_sections(text))
    parts = [(offset, block) for block, offset, _, _ in blocks]
    lines = text.splitlines(keepends=True)
    content = {n for block, _, line, _ in blocks
               for n in range(line, line + len(block.splitlines()))}
    offset, heading = 0, None
    for number, line in enumerate(lines, 1):
        indent = len(line) - len(line.lstrip(" "))
        if number not in content and line.strip():
            if heading is not None and indent <= heading:
                heading = None
            if line.strip() == "heading:":
                heading = indent
            elif heading is not None and indent == heading + 2 and line.lstrip().startswith("text:"):
                title = line.strip()[5:].strip().strip("\"'")
                parts.append((offset, "## " + title))
        offset += len(line)
    return "\n\n".join(part for _, part in sorted(parts))


def machine_paths(text):
    """A directory named home inside a public URL is still a web address."""
    return MACHINE.finditer(REMOTE.sub(lambda match: " " * len(match[0]), text))


def routed(target):
    return target.startswith("/") and not target.startswith("//") and not MACHINE.match(target)


def publication_checks(policy, pages, body, mask_code, heading_ids):
    ids, refs, findings = defaultdict(list), [], []

    def issue(path, text, offset, code, target, reason, review=False):
        findings.append(Finding(str(path), text.count("\n", 0, offset) + 1, code, reason,
                                target=target, column=offset - text.rfind("\n", 0, offset),
                                review=review))

    for path, text in pages.items():
        if policy.role(path) != "site":
            continue
        if path.name.lower().endswith(LANDING):
            # Read only direct scalar fields of the content block. The publisher
            # checks the complete landing structure and expands its navigation.
            block = re.search(r"^content:[ \t]*\r?\n((?:(?:[ \t#][^\n]*)?\r?\n|[ \t#][^\n]+$)+)", text, re.M)
            found = re.findall(r"^  id: +([a-z][\w:-]*)\s*$", block[1], re.M) if block else []
            if len(found) != 1:
                issue(path, text, 0, "publication-header", "", "Check the landing identity in the site compiler.")
            else:
                states = re.findall(r"^  lifecycle: *(.*)$", block[1], re.M)
                state = states[0].strip().strip("\"'") if states else None
                if len(states) > 1 or (state is not None and not re.fullmatch(r"[\w-]+", state)):
                    issue(path, text, 0, "publication-header", "", "Check the landing lifecycle with the publisher.")
                ids[found[0]].append((path, state))
        elif text.startswith("+++"):
            header = re.match(r"\A\+\+\+[ \t]*\r?\n([\s\S]*?)^\+\+\+[ \t]*\r?$", text, re.M)
            try:
                if not header:
                    raise ValueError("Incomplete publication header.")
                meta = tomllib.loads(header[1])
                entry = meta.get("content", meta)
                identity = entry.get("id")
                if not isinstance(identity, str) or not identity.strip():
                    raise ValueError("Missing publication identity.")
                ids[identity].append((path, entry.get("lifecycle")))
            except (ValueError, AttributeError) as exc:
                issue(path, text, 0, "publication-header", "", str(exc))
        visible = visible_body(path, text, body, mask_code)
        for match in re.finditer(r"(?<!\\)\[\[", visible):
            ref = REFERENCE.match(visible, match.start())
            address, _, label = (ref[1] if ref else "").replace("\\|", "|").partition("|")
            if not label.strip() or not address.startswith(("site:", "id:")):
                issue(path, text, match.start(), "publication-reference", address,
                      "Supply a labelled publication reference.")
            else:
                refs.append((path, text, match.start(), address))
    authored = defaultdict(list)
    for entries in ids.values():
        for page, state in entries:
            authored[page].append(state)
    for identity, source in policy.generated_ids.items():
        sources = authored[source]
        if len(sources) != 1:
            issue(source, "", 0, "scope-error", identity, "A generated identity requires a single site source.")
        else:
            ids[identity].append((source, sources[0]))
            issue(source, "", 0, "publication-output", identity,
                  "Verify the derived identity and its owner in the compiled site.", True)
    for identity, targets in ids.items():
        if len(targets) > 1:
            for path, _ in targets:
                issue(path, pages[path], 0, "duplicate-id", identity, "Multiple pages declare this identity.")
    anchors = {}
    for path, text, offset, address in refs:
        if address.startswith("id:"):
            key, _, fragment = address[3:].partition("#")
            targets = ids.get(unquote(key), [])
            if len(targets) != 1:
                issue(path, text, offset, "publication-id", address, "Expected one source for this identity.")
                continue
            target, state = targets[0]
            if state in ("withdrawn", "draft"):
                issue(path, text, offset, "publication-state", address,
                      "The target is a draft or has been withdrawn.")
                continue
            if fragment:
                if target not in anchors:
                    def site_anchors(text):
                        return heading_ids(text, site=True)
                    source = pages[target]
                    anchors[target] = site_anchors(landing_markdown(source) if target.name.lower().endswith(LANDING) else source)
                    notes = target.with_name("notes.md")
                    if target.stem.lower() == "index" and notes in pages and policy.role(notes) == "site":
                        anchors[target].update("gazette-notes-" + slug for slug in site_anchors(pages[notes]))
                if unquote(fragment) not in anchors[target]:
                    issue(path, text, offset, "publication-heading", address,
                          "Check the missing source heading against the published anchor.")
                    continue
        elif not re.fullmatch(r"site:[\w.-]+/[^\s]*", address):
            issue(path, text, offset, "publication-reference", address, "Supply a site and its public path.")
            continue
        issue(path, text, offset, "publication-output", address,
              "Verify the owner, emitted link and destination in this edition.", True)
    return findings
