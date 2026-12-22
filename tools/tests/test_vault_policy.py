"""Check retained pages, recovery questions and disclosure in a disposable Git vault."""

from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import vault
from vault_policy import missing_digest


class ReviewPolicyTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory())).resolve()
        self.enterContext(patch.dict(os.environ, {
            "HOME": str(self.root), "PATH": os.environ["PATH"],
            "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
        }, clear=True))
        vault.git(self.root, "init", "--template=", "-q")
        self.config = self.write("review.toml", "version = 1\n")
        self.home = self.write("README.md", "# Home\n")

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def pin(self):
        vault.git(self.root, "add", "--", ".")
        vault.git(self.root, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                  "commit", "-qm", "Retain the original pages")
        self.revision = vault.git(self.root, "rev-parse", "HEAD").decode().strip()

    def material(self, role, *paths, **fields):
        values = dict(role=role, revision=self.revision, paths=paths, **fields)
        return "[[material]]\n" + "".join(f"{key} = {json.dumps(value)}\n" for key, value in values.items())

    def load(self, declarations):
        self.config.write_text("version = 1\n" + declarations)
        policy = vault.Policy((self.root,), vaults=(self.root,), writable=(self.root,))
        vault.load_policy(policy, self.config, vault.git, vault.read_text, vault.has_symlink)
        return policy

    def cli(self, expected, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            result = vault.main(["--root", str(self.root), "--vault", str(self.root),
                                 "--review-policy", str(self.config), *args])
        self.assertEqual(result, expected, err.getvalue() or out.getvalue())
        return out.getvalue()

    def scan(self, expected, *args):
        return json.loads(self.cli(expected, "--json", "check", "--no-move-suggestions", *args))

    def test_only_the_recorded_missing_links_are_recovery_questions(self):
        page = self.write("past/page.md", "[a](gone.md) [b](gone.md)\n[kept](asset.txt)\n")
        asset = self.write("past/asset.txt", "retained")
        self.pin()
        # Capture the original destinations before the policy withholds them.
        missing = [f for f in vault.check(self.load(""), suggest_moves=False) if f.code == "missing-target"]
        self.assertEqual(len(missing), 2)
        self.load(self.material("snapshot", "past/"))
        self.assertTrue(any(f["code"] == "missing-target" and not f["review"] for f in self.scan(1)["findings"]))
        digest = missing_digest(missing, self.root)
        self.assertNotEqual(digest, missing_digest(missing[:1], self.root))
        policy = self.load(self.material("snapshot", "past/", missing=digest))
        self.assertFalse(policy.can_write(page))
        recorded = [f for f in self.scan(0)["findings"] if f["code"] == "missing-target"]
        self.assertEqual(len(recorded), 2)
        self.assertTrue(all(f["review"] and f["role"] == "snapshot" for f in recorded))
        self.assertEqual(len({f["column"] for f in recorded}), 2)
        self.assertNotIn("gone.md", json.dumps(recorded))

        later = self.write("past/later.md", "[new](lost.md)")
        self.assertTrue(any(f["path"] == str(later) and f["code"] == "missing-target" and not f["review"]
                            for f in self.scan(1)["findings"]))
        later.unlink()
        asset.unlink()
        failed = self.scan(1)
        self.assertFalse(failed["complete"])
        self.assertIn("evidence-error", {f["code"] for f in failed["findings"]})
        self.assertTrue(any(f["code"] == "missing-target" and f["line"] == 2 and not f["review"]
                            for f in failed["findings"]))

    def test_changed_page_and_unavailable_policy_fail_independently(self):
        page = self.write("past.md", "First edition")
        self.pin()
        rule = self.material("snapshot", "past.md")
        self.load(rule)
        self.scan(0)
        page.write_text("Revised edition")
        self.assertIn("evidence-error", {f["code"] for f in self.scan(1)["findings"]})
        self.config.write_text("version = 1\n" + rule.replace(self.revision, "0" * len(self.revision)))
        self.assertEqual(self.cli(2, "--json", "check"), "")

    def test_guard_requires_recorded_bytes_and_owner_only_access(self):
        self.pin()
        index = self.write("local.index", "Original index")
        index.chmod(0o600)
        digest = sha256(index.read_bytes()).hexdigest()
        policy = self.load(f'[[guard]]\nfile = "local.index"\nsha256 = "{digest}"\n')
        self.assertFalse(policy.can_write(index))
        self.assertTrue(any(f["code"] == "backup-review" and f["review"] for f in self.scan(0)["findings"]))
        for mode, text in ((0o644, "Original index"), (0o600, "Different index")):
            with self.subTest(mode=mode, text=text):
                index.write_text(text)
                index.chmod(mode)
                self.assertIn("evidence-error", {f["code"] for f in self.scan(1)["findings"]})

    def test_collection_needs_its_own_unsealed_readme_and_descendants(self):
        for name in ("box/README.md", "box/item.md", "outside.md", "Records/README.md", "Records/item.md"):
            self.write(name, "Retained")
        self.pin()
        entry = "box/README.md"
        member = "box/item.md"
        omitted = self.material("collection", member, entry=entry)
        for declarations in (
            omitted,
            self.material("snapshot", entry) + omitted,
            self.material("record", entry) + omitted,
            self.material("collection", "box/", entry=member),
            self.material("collection", "box/", "outside.md", entry=entry),
            self.material("collection", "Records/", entry="Records/README.md"),
        ):
            with self.subTest(declarations=declarations), self.assertRaises(ValueError):
                self.load(declarations)

    def test_collection_introduction_must_be_reached_from_living_pages(self):
        self.home.write_text("[Introduction](Docs/box/README.md)")
        self.write("Docs/box/README.md", "[Home](../../README.md)")
        item = self.write("Docs/box/item.md", "Original page")
        self.write("past.md", "[Old introduction](Docs/box/README.md)")
        self.pin()
        self.load(self.material("collection", "Docs/box/", entry="Docs/box/README.md")
                  + self.material("snapshot", "past.md"))
        self.assertTrue(any(f["path"] == str(item) and f["code"] == "unreachable" and f["review"]
                            for f in self.scan(0)["findings"]))
        self.home.write_text("[Only the snapshot remains](past.md)\n\n[unused]: Docs/box/README.md")
        self.assertTrue(any(f["path"] == str(item) and f["code"] == "unreachable" and not f["review"]
                            for f in self.scan(1)["findings"]))

    def test_protection_added_after_relink_preview_blocks_the_whole_write(self):
        self.home.write_text("[Old](old.md)")
        page = self.write("past.md", "[Old](old.md)")
        new = self.write("new.md", "Destination")
        self.pin()
        policy = self.load("")
        plan = vault.plan_relink(policy, self.root / "old.md", new)
        self.assertEqual({c.path for c in plan.changes}, {self.home, page})
        protected = self.load(self.material("snapshot", "past.md"))
        for current in (policy, protected):
            with self.subTest(reloaded=current is protected), self.assertRaises(ValueError):
                vault.apply_relink(current, plan)
        self.assertEqual([p.read_text() for p in (self.home, page)], ["[Old](old.md)"] * 2)

    def test_new_policy_does_not_reprint_old_prose(self):
        self.write("closed.md", "[sentinel](lost.md#old-fragment)")
        self.pin()
        self.load("")
        saved = self.write("first.json", json.dumps(self.scan(1)))
        self.load(self.material("restricted", "closed.md"))
        args = ("--against", str(saved))
        after = self.scan(1, *args)
        self.assertFalse(after["comparison"]["comparable"])
        summary = self.cli(1, "check", "--no-move-suggestions", "--summary", *args)
        for word in ("sentinel", "old-fragment"):
            self.assertNotIn(word, json.dumps(after) + summary)

    def test_protected_link_on_same_line_keeps_existing_source_identity(self):
        address = "https://docs.google.com/document/d/example/edit"
        self.home.write_text("[guide](guide.md#study) " + address)
        self.write("guide.md", "# Study\n[home](README.md) " + address)
        self.write("old.md", "# Study")
        self.pin()
        self.load(self.material("snapshot", "old.md"))
        saved = self.write("first.json", json.dumps(self.scan(0)))
        self.home.write_text("[study](old.md) " + self.home.read_text())
        delta = self.scan(0, "--against", str(saved))["comparison"]
        self.assertFalse(delta["introduced"] or delta["resolved"])
        guide = [r for r in delta["reread"] if (r["before"] or r["after"])[0]["target"].endswith("guide.md")]
        self.assertEqual([(len(r["before"]), len(r["after"])) for r in guide], [(1, 1)])
        self.assertEqual(len([p for p in delta["persisting"] if p["after"]["code"] == "source-home"]), 2)

    def test_working_link_cannot_identify_an_unlisted_page(self):
        self.write("closed.md", "# Closed")
        self.pin()
        self.load(self.material("restricted", "closed.md"))
        draft = self.write("work/notes.md", "[sentinel](../closed.md)\n[detail](../closed.md#hidden-fragment)")
        result = json.loads(self.cli(1, "--working-area", str(draft.parent), "--json", "check"))
        self.assertEqual([r["line"] for r in result["findings"] if r["code"] == "restricted-link"], [1, 2])
        self.assertNotIn("hidden-fragment", json.dumps(result))
        self.assertNotIn("sentinel", json.dumps(result))
        self.assertFalse(result["readers"])

    def test_guarded_text_and_incoming_are_protected(self):
        page = self.write("note.md", "[sentinel](README.md)")
        page.chmod(0o600)
        self.home.write_text("[input](note.md)")
        self.pin()
        digest = sha256(page.read_bytes()).hexdigest()
        self.load(f'[[guard]]\nfile = "note.md"\nsha256 = "{digest}"\n')
        incoming = json.loads(self.cli(0, "--json", "incoming", str(self.home)))["incoming"]
        self.assertTrue(incoming[0]["protected"])
        self.assertNotIn("sentinel", json.dumps(self.scan(0)))

    def test_pinned_former_location_and_its_parent_block_relink(self):
        old = self.write("box/old.md", "[asset](asset.txt)")
        self.write("box/asset.txt", "retained")
        self.pin()
        policy = self.load(self.material("snapshot", "box/old.md"))
        new = self.root / "new"
        new.mkdir()
        moved = old.rename(new / "deep.md")
        for former, current in ((old, moved), (old.parent, new)):
            if former == old.parent:
                former.rename(self.root / "previous")
            with self.assertRaises(ValueError):
                vault.plan_relink(policy, former, current)
        self.assertEqual(moved.read_text(), "[asset](asset.txt)")

    def test_comparison_keeps_distinct_aliases_without_disclosing_their_text(self):
        aliases = "---\naliases: [unlisted-one, unlisted-two]\n---\n"
        closed = self.write("closed.md", aliases + "[internal-evidence](README.md)")
        self.write("past.md", "[snapshot-evidence](README.md)")
        self.home.write_text(aliases + "[forbidden-label](closed.md?hidden-query) [history](past.md)\n")
        self.pin()
        self.load(self.material("restricted", "closed.md") + self.material("snapshot", "past.md"))
        first = self.scan(1)
        incoming = json.loads(self.cli(0, "--json", "incoming", str(closed)))["incoming"]
        self.assertEqual([(row["path"], row["line"]) for row in incoming], [(str(self.home), 4)])
        saved = self.write("first.json", json.dumps(first))
        self.home.write_text(aliases + "[history](past.md)\n")
        against = ("--against", str(saved))
        last = self.scan(0, *against)
        summary = self.cli(0, "check", "--no-move-suggestions", "--summary", *against)
        self.assertTrue(last["comparison"]["comparable"])
        self.assertTrue(any(pair["before"]["code"] == "restricted-link"
                            for pair in last["comparison"]["resolved"]))
        identities = []
        for scan in (first, last):
            keys = {f["target"] for f in scan["findings"]
                    if f["path"] == str(closed) and f["code"] == "shared-alias"}
            self.assertEqual(len(keys), 2)
            self.assertNotIn("", keys)
            identities.append(keys)
        self.assertEqual(*identities)
        for marker in ("unlisted-one", "unlisted-two", "internal-evidence", "snapshot-evidence",
                       "forbidden-label", "hidden-query"):
            self.assertNotIn(marker, json.dumps([first, last, incoming, summary]))


if __name__ == "__main__":
    unittest.main()
