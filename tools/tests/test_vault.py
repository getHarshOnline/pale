"""Exercise repairs on disposable trees; checks never alter the real vault."""

from contextlib import redirect_stderr, redirect_stdout
from datetime import date
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import vault


class VaultTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        self.documents = self.root / "knowledge"
        self.repositories = self.root / "repositories"
        self.documents.mkdir()
        self.repositories.mkdir()
        self.policy = vault.Policy((self.documents, self.repositories), (self.documents,),
                                   (self.documents, self.repositories))

    def scan_report(self, *, suggest_moves=True):
        readers = []
        findings = vault.check(self.policy, readers=readers, suggest_moves=suggest_moves)
        return vault.check_report(self.policy, findings, readers, suggest_moves=suggest_moves)

    def write(self, path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def command(self, repo, *args):
        return subprocess.run(["git", "-C", str(repo), *args], check=True,
                              capture_output=True).stdout

    def repository(self):
        repo = self.repositories / "product"
        repo.mkdir()
        self.command(repo, "init", "-q")
        self.command(repo, "config", "user.name", "Fixture")
        self.command(repo, "config", "user.email", "fixture@example.invalid")
        self.command(repo, "config", "commit.gpgsign", "false")
        return repo

    def commit(self, repo):
        self.command(repo, "add", ".")
        self.command(repo, "commit", "-qm", "Fixture")

    def codes(self, **kwargs):
        return {f.code for f in vault.check(self.policy, **kwargs)}

    def test_markdown_destinations_keep_exact_offsets(self):
        text = ('[one](<a b.md> "Title") [two](a(b).md#part)\n'
                '[three][ref]\n[ref]: ../c%20d.md "title"\n'
                '<https://example.invalid/test> <a href="e.md">E</a>\n'
                '`[ignored](absent.md)`\n```md\n[ignored](absent.md)\n```\n'
                '    [ignored](absent.md)\n<!-- [ignored](absent.md) -->\n')
        links = vault.markdown_links(text)
        self.assertEqual([link.target for link in links],
                         ["a b.md", "a(b).md#part", "../c%20d.md", "https://example.invalid/test", "e.md"])
        for link in links:
            self.assertEqual(text[link.start:link.end], link.target)

    def test_file_move_updates_both_roots_and_moved_page_links(self):
        old = self.write(self.documents / "old.md", '[asset](asset.txt)\n[self](#title)\n# Title\n')
        self.write(self.documents / "asset.txt", "original")
        incoming = self.write(self.repositories / "README.md", '[page](../knowledge/old.md#title)\n')
        new = self.documents / "deeper" / "new name.md"
        new.parent.mkdir()
        old.rename(new)
        plan = vault.plan_relink(self.policy, old, new)
        self.assertEqual(plan.findings, [])
        self.assertEqual(len(plan.changes), 2)
        self.assertIn("old.md", incoming.read_text())
        vault.apply_relink(self.policy, plan)
        self.assertIn("deeper/new%20name.md#title", incoming.read_text())
        self.assertIn("[asset](../asset.txt)", new.read_text())
        self.assertIn("[self](#title)", new.read_text())
        self.assertNotIn("missing-target", self.codes())

    def test_incoming_links_cross_roots_and_keep_destination_locations(self):
        target = self.write(self.documents / "a page.md", '# Page\n[self](#page)\n')
        source = self.write(self.repositories / "README.md",
                            '[inline](../knowledge/a%20page.md?view=one#page)\n'
                            '[reference][p]\n[p]: <../knowledge/a page.md>\n'
                            '<a href="../knowledge/a%20page.md#page">HTML</a>\n'
                            '[other](../knowledge/a%20page.md.bak)\n'
                            '`[code](../knowledge/a%20page.md)`\n'
                            '```md\n[code](../knowledge/a%20page.md)\n```\n')
        original = self.write(self.documents / 'Records' / 'original.md', '[page](../a%20page.md)\n')
        protected = self.write(self.repositories / 'client' / 'README.md', '[page](../../knowledge/a%20page.md)\n')
        self.policy.protected = (protected.parent,)
        self.policy.roots += (self.repositories,)
        (self.repositories / 'alias.md').symlink_to(source)
        before = {p: p.read_bytes() for p in (target, source, original, protected)}
        links, findings = vault.incoming_links(self.policy, target)
        self.assertEqual(findings, [])
        self.assertEqual([(link.line, link.kind) for link in links if link.path == str(source)],
                         [(1, 'markdown'), (3, 'markdown'), (4, 'html')])
        self.assertEqual({link.path for link in links if link.protected}, {str(original), str(protected)})
        self.assertEqual(len(links), 5)
        self.assertEqual(before, {p: p.read_bytes() for p in before})

    def test_incoming_links_find_missing_paths_and_cargo_references(self):
        missing = self.documents / 'missing'
        cargo = self.write(self.repositories / 'Cargo.toml', '[dependencies]\nthing = { path = "../knowledge/missing" }\n')
        links, findings = vault.incoming_links(self.policy, missing)
        self.assertEqual(findings, [])
        self.assertEqual([(link.path, link.line, link.kind) for link in links], [(str(cargo), 2, 'cargo')])
        with self.assertRaisesRegex(ValueError, 'declared search root'):
            vault.incoming_links(self.policy, self.root / 'outside.md')

    def test_incoming_cli_preserves_matches_when_a_file_cannot_be_read(self):
        target = self.documents / 'missing.md'
        source = self.write(self.documents / 'README.md', '[page](missing.md)\n')
        broken = self.documents / 'broken.md'
        broken.write_bytes(b'\xff')
        args = ['--root', str(self.documents), '--json', 'incoming', str(target)]
        output = io.StringIO()
        with redirect_stdout(output):
            status = vault.main(args)
        result = json.loads(output.getvalue())
        self.assertEqual(status, 1)
        self.assertEqual(result['target'], str(target))
        self.assertEqual(result['changes'], [])
        self.assertEqual([link['path'] for link in result['incoming']], [str(source)])
        self.assertEqual([finding['code'] for finding in result['findings']], ['read-error'])

    def test_incoming_cli_reports_empty_and_partial_scans_distinctly(self):
        target = self.documents / 'missing.md'
        args = ['--root', str(self.documents), 'incoming', str(target)]
        output = io.StringIO()
        with redirect_stdout(output):
            status = vault.main(args)
        self.assertEqual(status, 0)
        self.assertIn('0 incoming links in the selected roots', output.getvalue())
        failure = vault.Finding(str(self.documents), 1, 'read-error', 'Access denied')
        output = io.StringIO()
        with patch.object(vault, 'inventory', return_value=([], [], [failure])), redirect_stdout(output):
            status = vault.main(args)
        self.assertEqual(status, 1)
        self.assertIn('incomplete scan', output.getvalue())

    def test_directory_move_repairs_cargo_and_reference_definitions(self):
        old = self.documents / "bundle"
        self.write(old / "README.md", '[inside](inner.md)\n[back]: ../home.md\n')
        self.write(old / "inner.md", "# Inner\n")
        self.write(self.documents / "home.md", "Home")
        self.write(old / "Cargo.toml", '[dependencies]\ncore = { path = "../../repositories/core" }\n')
        cargo = self.write(self.repositories / "Cargo.toml", '[dependencies]\napp = { path = "../knowledge/bundle" }\n')
        (self.repositories / "core").mkdir()
        new = self.documents / "deeper" / "bundle"
        new.parent.mkdir()
        old.rename(new)
        plan = vault.plan_relink(self.policy, old, new)
        self.assertEqual(plan.findings, [])
        vault.apply_relink(self.policy, plan)
        self.assertIn("../knowledge/deeper/bundle", cargo.read_text())
        self.assertIn("../../../repositories/core", (new / "Cargo.toml").read_text())
        self.assertIn("[inside](inner.md)", (new / "README.md").read_text())
        self.assertIn("[back]: ../../home.md", (new / "README.md").read_text())

    def test_prefix_matches_path_components_only(self):
        new = self.write(self.documents / "new.md", "# New")
        incoming = self.write(self.documents / "index.md", '[keep](older.md) [change](old.md)')
        self.write(self.documents / "older.md", "Older")
        vault.apply_relink(self.policy, vault.plan_relink(self.policy, self.documents / "old.md", new))
        self.assertEqual(incoming.read_text(), '[keep](older.md) [change](new.md)')

    def test_html_queries_and_unicode_survive_relink(self):
        new = self.write(self.documents / "café.md", "# Café")
        source = self.write(self.documents / "README.md", '<a href="old.md?a=1&amp;b=2#caf%C3%A9">Link</a>')
        vault.apply_relink(self.policy, vault.plan_relink(self.policy, self.documents / "old.md", new))
        self.assertIn('caf%C3%A9.md?a=1&amp;b=2#caf%C3%A9', source.read_text())

    def test_original_and_client_links_block_apply(self):
        new = self.write(self.documents / "new.md", "New")
        source = self.write(self.documents / "Records" / "original.md", '[old](../old.md)')
        client = self.write(self.repositories / "client" / "README.md", '[old](../../knowledge/old.md)')
        self.policy.protected = (client.parent,)
        before = source.read_bytes(), client.read_bytes()
        plan = vault.plan_relink(self.policy, self.documents / "old.md", new)
        self.assertEqual([f.code for f in plan.findings], ["protected-repair", "protected-repair"])
        with self.assertRaises(ValueError):
            vault.apply_relink(self.policy, plan)
        self.assertEqual(before, (source.read_bytes(), client.read_bytes()))

    def test_stale_plan_changes_no_files(self):
        new = self.write(self.documents / "new.md", "New")
        first = self.write(self.documents / "a.md", '[old](old.md)')
        last = self.write(self.documents / "z.md", '[old](old.md)')
        plan = vault.plan_relink(self.policy, self.documents / "old.md", new)
        last.write_text("Changed by another writer")
        with self.assertRaisesRegex(ValueError, "File changed"):
            vault.apply_relink(self.policy, plan)
        self.assertEqual(first.read_text(), '[old](old.md)')

    def test_relink_requires_explicit_writable_roots_and_completed_move(self):
        old = self.write(self.documents / "old.md", "Old")
        new = self.write(self.documents / "new.md", "New")
        with self.assertRaisesRegex(ValueError, "after the move"):
            vault.plan_relink(self.policy, old, new)
        old.unlink()
        self.policy.writable = ()
        with self.assertRaisesRegex(ValueError, "writable"):
            vault.plan_relink(self.policy, old, new)

    def test_symlink_destinations_never_written(self):
        outside = self.write(self.root / "outside.md", "Outside")
        link = self.documents / "new.md"
        link.symlink_to(outside)
        with self.assertRaisesRegex(ValueError, "writable"):
            vault.plan_relink(self.policy, self.documents / "old.md", link)
        self.assertEqual(outside.read_text(), "Outside")

    def test_cargo_comments_and_examples_do_not_become_paths(self):
        text = ('[package]\nname = "fixture"\nversion = "0.0.0"\n'
                'description = "example path = \'bad\'"\n# path = "bad"\n'
                '[dependencies]\na = { path = "../actual" }\n')
        self.assertEqual([l.target for l in vault.cargo_links(text)], ["../actual"])

    def test_unclosed_inline_link_is_not_rewritten(self):
        self.assertEqual(vault.markdown_links('[text](old.md\n'), [])

    def test_footnote_body_is_not_a_link_destination(self):
        self.assertEqual(vault.markdown_links('[^1]: This is a footnote.\n'), [])

    def test_full_and_collapsed_references_must_be_defined(self):
        text = '[one][Absent]\n[two][]\n[three][KNOWN]\n[known]: there.md\n'
        self.assertEqual(vault.undefined_references(text), [1, 2])

    def test_inline_code_in_heading_contributes_to_anchor(self):
        self.assertIn('use-the-tool', vault.heading_ids('# Use the `tool`\n'))

    def test_sealed_material_keeps_its_links_as_written(self):
        sealed = self.write(self.documents / "study/production/notes.md", "[old](docs/gone.md)\n")
        source = self.write(self.documents / "study/source-library/brief.md", "[old](gone.md)\n")
        living = self.write(self.documents / "study/README.md", "[notes](production/notes.md)\n[gone](gone.md)\n")
        self.policy.protected = (sealed.parent,)
        self.policy.original_names = ("source-library",)
        missing = {f.path for f in vault.check(self.policy, suggest_moves=False) if f.code == "missing-target"}
        self.assertEqual(missing, {str(living)})
        self.assertNotIn(str(source), missing)

    def test_explicit_heading_attribute_supplies_its_own_anchor(self):
        ids = vault.heading_ids("## Follow a command through Weave's runtime {#follow-a-command}\n")
        self.assertIn('follow-a-command', ids)
        self.assertIn('follow-a-command-through-weaves-runtime', ids)

    def test_missing_link_in_empty_repository_still_reported(self):
        repo = self.repository()
        self.write(repo / "README.md", '[missing](old.md)')
        self.assertIn("missing-target", self.codes())

    def test_git_rename_chain_has_no_old_path_filter(self):
        repo = self.repository()
        old = self.write(repo / "old.md", "# Meaning\n" * 20)
        self.commit(repo)
        middle = repo / "middle.md"
        old.rename(middle)
        self.commit(repo)
        new = repo / "other" / "new.md"
        new.parent.mkdir()
        middle.rename(new)
        self.commit(repo)
        self.assertEqual(vault.Moves([repo]).candidates(old), (str(new),))

    def test_untracked_exact_content_and_ambiguous_copies(self):
        repo = self.repository()
        old = self.write(repo / "old.md", "# Original account\n")
        self.commit(repo)
        old.unlink()
        new = self.write(repo / "new.md", "# Original account\n")
        self.assertEqual(vault.Moves([repo]).candidates(old), (str(new),))
        duplicate = self.write(repo / "duplicate.md", new.read_text())
        self.assertEqual(vault.Moves([repo]).candidates(old), tuple(sorted((str(duplicate), str(new)))))
        duplicate.write_text("Different")
        new.write_text("Edited")
        self.assertEqual(vault.Moves([repo]).candidates(old), ())

    def test_last_committed_content_after_deletion(self):
        repo = self.repository()
        old = self.write(repo / "old.md", "# Older content\n")
        self.commit(repo)
        old.unlink()
        self.commit(repo)
        new = self.write(repo / "untracked.md", "# Older content\n")
        self.assertEqual(vault.Moves([repo]).candidates(old), (str(new),))

    def test_rename_candidates_are_reported_without_repair(self):
        repo = self.repository()
        old = self.write(repo / "old.md", "# Original\n")
        self.commit(repo)
        new = repo / "new.md"
        old.rename(new)
        incoming = self.write(self.documents / "README.md", '[missing](../repositories/product/old.md)')
        findings = vault.check(self.policy)
        missing = next(f for f in findings if f.code == "missing-target")
        self.assertEqual(missing.line, 1)
        self.assertEqual(missing.candidates, (str(new),))
        self.assertIn("old.md", incoming.read_text())

    def test_actual_broken_link_fails_without_change(self):
        path = self.write(self.documents / "README.md", '# Root\n\n[broken](absent.md)\n')
        before = path.read_bytes()
        self.assertIn("missing-target", self.codes())
        self.assertEqual(path.read_bytes(), before)

    def test_malformed_url_is_reported_instead_of_crashing_private_checks(self):
        self.write(self.documents / "README.md", '[bad](https://[broken)\n')
        self.assertIn("read-error", self.codes())

    def test_heading_links_allow_existing_targets_and_report_missing_headings(self):
        root = self.write(self.documents / "README.md",
                          '# Root\n[self](#root)\n[page](page.md#present)\n'
                          '[repo](../repositories/README.md#a-1)\n[broken](page.md#absent)\n')
        self.write(self.documents / "page.md", '# Present\n[back](README.md)\n')
        self.write(self.repositories / "README.md", '# A\n# A\n[second](#a-1)\n')
        findings = vault.check(self.policy)
        self.assertNotIn("private-heading-link", {finding.code for finding in findings})
        self.assertEqual([(finding.path, finding.line) for finding in findings if finding.code == "missing-heading"],
                         [(str(root), 5)])

    def test_navigation_tags_aliases_and_google_home(self):
        self.write(self.documents / "README.md", '---\ntags: [project]\n---\n[page](page.md)\nhttps://docs.google.com/document/d/abc/edit\n')
        self.write(self.documents / "page.md", '---\ntags: [other, research/a, writing/b, engineering/c]\naliases: [Other]\n---\n[back](README.md)\nhttps://docs.google.com/document/d/abc/edit?x=1\n')
        self.write(self.documents / "Other.md", '---\ntags: [project]\n---\nNo route\n')
        codes = self.codes()
        self.assertTrue({"subject-tag", "topic-tags", "shared-alias", "source-home", "parent-route", "unreachable"} <= codes)

    def test_domain_hub_is_route_without_changing_subject(self):
        self.write(self.documents / "README.md", '---\ntags: [project]\n---\n[hub](Docs/Research/README.md)\n')
        self.write(self.documents / "Docs/Research/README.md", '---\ntags: [project]\n---\n[page](detail.md)\n[up](../../README.md)\n')
        self.write(self.documents / "Docs/Research/detail.md", '---\ntags: [project]\n---\n[up](README.md)\n')
        self.assertFalse({"unreachable", "parent-route", "subject-tag"} & self.codes())

    def test_explicit_footer_cannot_skip_its_readme(self):
        self.write(self.documents / "README.md", '[child](child/README.md)\n')
        self.write(self.documents / "child/README.md", '[page](page.md)\n[back](../README.md)\n')
        page = self.write(self.documents / "child/page.md", '[earlier link](README.md)\nPart of [root](../README.md).\n')
        self.assertTrue(any(f.code == "parent-route" and f.path == str(page) for f in vault.check(self.policy)))

    def test_metadata_quoted_commas_and_invalid_lists(self):
        parsed = vault.metadata('---\naliases: ["One, two", \'Three\']\ntags:\n  - subject\n  - research/topic\n---\n')
        self.assertEqual(parsed["aliases"], ["One, two", "Three"])
        with self.assertRaises(ValueError):
            vault.metadata('---\ntags: [broken\n---\n')

    def test_public_repo_cannot_link_private_tree(self):
        repo = self.repository()
        self.policy.public_roots = (repo,)
        self.write(self.documents / "private.md", "Private")
        self.write(repo / "README.md", '[private](../../knowledge/private.md)\nA /Users/example/private path.\n')
        self.assertTrue({"public-private-path", "public-local-link"} <= self.codes(suggest_moves=False))

    def test_private_repository_with_remote_keeps_private_links(self):
        repo = self.repository()
        self.command(repo, "remote", "add", "origin", "https://example.invalid/private.git")
        self.write(self.documents / "private.md", "Private")
        self.write(repo / "README.md", '[private](../../knowledge/private.md)\nA /Users/example/private path.\n')
        self.assertFalse({"public-private-path", "public-local-link"} & self.codes(suggest_moves=False))

    def test_cli_publication_scope_does_not_require_remote(self):
        repo = self.repository()
        self.write(repo / "README.md", 'A /Users/example/private path.\n')
        output = io.StringIO()
        with redirect_stdout(output):
            result = vault.main(["--root", str(repo), "--public-root", str(repo), "--json", "check"])
        self.assertEqual(result, 1)
        self.assertIn("public-private-path", {f["code"] for f in json.loads(output.getvalue())["findings"]})

    def test_list_continuation_links_are_checked_and_relinked(self):
        source = self.write(self.documents / "README.md", '- Parent\n    [Child](old.md)\n')
        self.assertTrue(any(f.code == "missing-target" and f.line == 2 for f in vault.check(self.policy)))
        new = self.write(self.documents / "new.md", "# New")
        vault.apply_relink(self.policy, vault.plan_relink(self.policy, self.documents / "old.md", new))
        self.assertEqual(source.read_text(), '- Parent\n    [Child](new.md)\n')

    def test_list_code_blocks_stay_out_of_link_repairs(self):
        text = ('- Parent\n    [Child](child.md)\n\n'
                '      [code](ignore.md)\n\n'
                '    - Nested\n      [Grandchild](grandchild.md)\n\n'
                '          [code](ignore.md)\n\n'
                '- Next\n\n  ```md\n  [code](ignore.md)\n  ```\n\n'
                'Paragraph outside the list.\n\n    [code](ignore.md)\n')
        self.assertEqual([link.target for link in vault.markdown_links(text)], ['child.md', 'grandchild.md'])

    def test_inline_code_cannot_supply_an_html_anchor(self):
        self.write(self.repositories / "README.md", '`<a id="missing"></a>`\n[go](#missing)\n')
        self.assertIn("missing-heading", self.codes())
        text = '# Use `tool`\n<a id="real"></a>\n`<a id="fake"></a>`\n'
        self.assertEqual(vault.heading_ids(text), {"use-tool", "real"})
        self.assertNotIn("escaped", vault.heading_ids('`&lt;a id="escaped"&gt;&lt;/a&gt;`\n'))

    def test_parked_output_checks_use_task_end_not_file_age(self):
        working = self.documents / "Codex"
        task = self.write(working / "finished" / "note.md", "Working note")
        self.write(self.documents / "README.md", '[working](Codex/finished/note.md)\n[chat](codex://threads/example)\nReasoning is in [records](Records/README.md).\n')
        self.write(self.documents / "Records/README.md", 'inode: 456\n')
        (self.documents / "Records/Evidence").mkdir()
        build = self.write(self.repositories / "build/output.bin", "12345")
        hook = self.write(self.root / "hooks.json", '{"command": "old-surface check"}')
        self.policy.working_areas = (working,)
        self.policy.task_ends = {task.parent: date(2020, 1, 1)}
        self.policy.build_roots = (build.parent,)
        self.policy.build_limit = 4
        self.policy.hooks = (hook,)
        self.policy.retired_commands = ("old-surface",)
        native_size = vault.BuildSize(str(build.parent), 5, 1, 0, True, ())
        with patch.object(vault, "measure", return_value=native_size):
            self.assertTrue({"working-link", "reason-in-records", "record-metadata", "parked-evidence", "ended-task-output", "build-size", "retired-hook"} <= self.codes())
        self.policy.task_ends = {}
        self.assertNotIn("ended-task-output", self.codes())

    def test_cli_is_read_only_and_roots_are_independent_of_cwd(self):
        path = self.write(self.documents / "README.md", '[broken](absent.md)')
        output = io.StringIO()
        previous = Path.cwd()
        try:
            os.chdir(self.repositories)
            with redirect_stdout(output):
                result = vault.main(["--root", str(self.documents), "--json", "check", "--no-move-suggestions"])
        finally:
            os.chdir(previous)
        self.assertEqual(result, 1)
        self.assertEqual(json.loads(output.getvalue())["findings"][0]["path"], str(path))
        self.assertEqual(path.read_text(), '[broken](absent.md)')

    def test_cli_invalid_root_is_error(self):
        with redirect_stderr(io.StringIO()):
            result = vault.main(["--root", str(self.root / "absent"), "check"])
        self.assertEqual(result, 2)

    def tag_policy(self):
        standard = self.write(self.documents / "standard.md",
                              '| Root | Topics |\n| --- | --- |\n'
                              '| `engineering` | code |\n| `design` | appearance |\n'
                              '| `family` | care |\n')
        self.write(self.documents / "owner" / "README.md", '---\ntags: [owner]\n---\n# Owner\n')
        graph = self.write(self.documents / ".obsidian" / "graph.json", json.dumps({
            "scale": 0.03902778042419557, "showTags": False,
            "colorGroups": [
                {"query": "tag:#engineering -tag:#design", "color": {"a": 1, "rgb": 31487}},
                {"query": 'tag:#engineering path:"Personal"', "color": {"a": .5, "rgb": 3}},
                {"query": "tag:#personal", "color": {"a": 1, "rgb": 8}},
                {"query": "tag:#design -tag:#private", "color": {"a": 1, "rgb": 9}},
            ]}, indent=2))
        policy = vault.Policy((self.documents,), vaults=(self.documents,), writable=(self.documents,),
                              topic_standard=standard, graphs=(graph,))
        return policy, standard, graph

    def test_topic_table_rejects_missing_duplicate_or_malformed_roots(self):
        for text in ('No table', '| Root | Topics |\n| --- | --- |\n',
                     '| Root | Topics |\n| --- | --- |\n| `code` | one |\n| `code` | two |\n',
                     '| Root | Topics |\n| --- | --- |\n| `Bad Root` | one |\n'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                vault.topic_table(text)

    def test_graph_uses_table_and_preserves_preferences_and_custom_groups(self):
        policy, standard, graph = self.tag_policy()
        before = json.loads(graph.read_text())
        plan = vault.plan_tags(policy)
        self.assertEqual(graph.read_text(), plan.changes[0].before.decode())
        vault.apply_relink(policy, plan)
        after = json.loads(graph.read_text())
        expected = json.loads(json.dumps(before))
        expected['colorGroups'][0]['query'] = 'tag:#engineering -tag:#design -tag:#family'
        expected['colorGroups'][3]['query'] = 'tag:#design -tag:#engineering -tag:#family -tag:#private'
        self.assertEqual(after, expected)
        self.assertEqual(vault.plan_tags(policy).changes, [])
        # A new root changes exclusions without editing code or graph configuration.
        standard.write_text(standard.read_text() + '| `research` | inquiry |\n')
        plan = vault.plan_tags(policy)
        vault.apply_relink(policy, plan)
        self.assertEqual(json.loads(graph.read_text())['colorGroups'][0]['query'],
                         'tag:#engineering -tag:#design -tag:#family -tag:#research')

    def test_subject_difference_is_review_only_and_can_be_explicitly_retained(self):
        policy, _, _ = self.tag_policy()
        page = self.write(self.documents / 'owner' / 'Docs' / 'Brand.md',
                          '---\ntags: [owner/brand, design]\n---\n# Brand\n')
        plan = vault.plan_tags(policy)
        reviews = [f for f in plan.findings if f.code == 'subject-tag']
        self.assertTrue(reviews and all(f.review for f in reviews))
        self.assertNotIn(page, [c.path for c in plan.changes])
        retained = vault.plan_tags(policy, {page: 'owner/brand'})
        self.assertFalse(any(f.path == str(page) for f in retained.findings))
        self.assertNotIn(page, [c.path for c in retained.changes])
        vault.apply_relink(policy, plan)
        self.assertEqual(vault.metadata(page.read_text())['tags'][0], 'owner/brand')

    def test_explicit_subject_repair_preserves_manual_tags_comments_and_body(self):
        policy, _, _ = self.tag_policy()
        before = ('---\ndescription: Keep this.\ntags:\n'
                  '  # The subject follows.\n  - wrong # retained comment\n'
                  '  - engineering/code\n  - personal-label\naliases: [One]\n---\nBody stays.\n')
        page = self.write(self.documents / 'owner' / 'Docs' / 'Page.md', before)
        plan = vault.plan_tags(policy, {page: 'owner'})
        vault.apply_relink(policy, plan)
        self.assertEqual(page.read_text(), before.replace('- wrong #', '- owner #'))

    def test_missing_subject_preserves_existing_topic_and_inline_manual_tags(self):
        for source in ('---\ntags: [engineering/code, manual-label]\n---\nBody\n',
                       '---\ntags:\n  - engineering/code\n  - manual-label\n---\nBody\n',
                       '---\ntype: guide\n---\nBody\n'):
            after = vault.set_subject(source, 'owner', ('engineering',))
            self.assertEqual(vault.metadata(after)['tags'],
                             ['owner', 'engineering/code', 'manual-label'] if 'tags:' in source else ['owner'])
            self.assertTrue(after.endswith('---\nBody\n'))

    def test_tag_repairs_reject_originals_clients_and_symlinks(self):
        policy, _, graph = self.tag_policy()
        original = self.write(self.documents / 'owner' / 'Docs' / 'Records' / 'Original.md', '---\ntags: [old]\n---\n')
        client = self.write(self.documents / 'client' / 'Docs' / 'Page.md', original.read_text())
        link = self.documents / 'linked.md'
        link.symlink_to(client)
        policy.protected = (client.parent.parent,)
        before = graph.read_bytes(), original.read_bytes(), client.read_bytes()
        plan = vault.plan_tags(policy, {original: 'owner', client: 'owner', link: 'owner'})
        self.assertEqual(sum(f.code == 'protected-repair' for f in plan.findings), 3)
        with self.assertRaises(ValueError):
            vault.apply_relink(policy, plan)
        self.assertEqual(before, (graph.read_bytes(), original.read_bytes(), client.read_bytes()))

    def test_tag_apply_rejects_stale_standard_or_graph_before_writing(self):
        policy, standard, graph = self.tag_policy()
        page = self.write(self.documents / 'owner' / 'Docs' / 'Page.md', '---\ntags: [old]\n---\n')
        original = page.read_bytes()
        plan = vault.plan_tags(policy, {page: 'owner'})
        standard.write_text(standard.read_text() + '| `research` | inquiry |\n')
        with self.assertRaisesRegex(ValueError, 'Repair input changed'):
            vault.apply_relink(policy, plan)
        self.assertEqual(page.read_bytes(), original)
        plan = vault.plan_tags(policy, {page: 'owner'})
        graph.write_text('{}')
        with self.assertRaisesRegex(ValueError, 'File changed'):
            vault.apply_relink(policy, plan)
        self.assertEqual(page.read_bytes(), original)

    def test_tag_cli_review_is_success_and_apply_is_explicit(self):
        policy, standard, graph = self.tag_policy()
        page = self.write(self.documents / 'owner' / 'Docs' / 'Brand.md', '---\ntags: [owner/brand]\n---\n')
        before = graph.read_bytes(), page.read_bytes()
        args = ['--root', str(self.documents), '--vault', str(self.documents), '--writable', str(self.documents),
                '--topic-standard', str(standard), '--graph', str(graph), '--json', 'tags']
        output = io.StringIO()
        with redirect_stdout(output):
            result = vault.main(args)
        self.assertEqual(result, 0)
        self.assertTrue(all(f['review'] for f in json.loads(output.getvalue())['findings']))
        self.assertEqual(before, (graph.read_bytes(), page.read_bytes()))
        with redirect_stdout(io.StringIO()):
            result = vault.main([*args, '--subject', str(page) + '=owner/brand', '--apply'])
        self.assertEqual(result, 0)
        self.assertEqual(page.read_bytes(), before[1])
        self.assertNotEqual(graph.read_bytes(), before[0])


    def test_occurrences_are_not_messages_or_line_numbers(self):
        page = self.write(self.documents / "README.md", "[a](bad.md) [b](bad.md)\n[c](other.md)\n")
        def scan():
            return self.scan_report(suggest_moves=False)
        first = scan()
        self.assertEqual(len(first["findings"]), 3)
        self.assertEqual([f["column"] for f in first["findings"][:2]], [5, 17])
        incoming, _ = vault.incoming_links(self.policy, page.parent / "bad.md")
        self.assertEqual(len(incoming), 2)
        page.write_text("\n[a](bad.md) [b](bad.md)\n[c](new.md)\n")
        second = scan()
        delta = vault.compare(first, second)
        self.assertEqual([len(delta[k]) for k in ("introduced", "resolved", "persisting")], [1, 1, 2])
        self.assertTrue(delta["introduced"][0]["after"]["target"].endswith("new.md"))
        self.assertEqual(delta["persisting"][0]["after"]["line"], 2)
        page.write_bytes(b"\xff")
        incomplete = vault.compare(first, scan())
        self.assertFalse(incomplete["comparable"])
        self.assertFalse(incomplete["resolved"])
        self.assertTrue(incomplete["unverified"])
        self.policy.roots = (self.repositories,)
        self.assertFalse(vault.compare(first, scan())["same_scope"])

    def test_shortcut_does_not_resolve_a_lost_source_or_hide_a_private_link(self):
        folder = self.documents / "work"
        self.policy.working_areas = (folder,)
        source = self.write(folder / "copy" / "source.md", "[lost](missing.md)")
        self.write(self.documents / "README.md", "[live](work/copy/source.md)")
        self.write(folder / "notes.md", "[see](copy/source.md#title)")
        before = self.scan_report(suggest_moves=False)
        moved = self.root / "out"
        source.parent.rename(moved)
        source.parent.symlink_to(moved, target_is_directory=True)
        after = self.scan_report(suggest_moves=False)
        links = {(f["role"], f["review"]) for f in after["findings"] if f["code"] == "linked-target"}
        self.assertEqual(links, {("private", False), ("working", True)})
        comparison = vault.compare(before, after)
        self.assertEqual(comparison["coverage_lost"], [str(source)])
        self.assertFalse(comparison["resolved"])
        self.assertFalse(comparison["comparable"])
        self.assertFalse(self.policy.can_write(source))

    def test_unreferenced_file_replaced_with_link_is_not_a_fix(self):
        page = self.write(self.repositories / "source.md", "[x](gone.md)")
        first = self.scan_report()
        saved = page.rename(self.root / "retained.md")
        page.symlink_to(saved)
        delta = vault.compare(first, self.scan_report())
        self.assertFalse(delta["resolved"])
        self.assertEqual(delta["unverified"][0]["before"]["code"], "missing-target")

    def test_both_reasons_for_one_heading_and_incomplete_comparisons(self):
        page = self.write(self.repositories / "read.md",
                          "[Who took part](a.md#study)\n[Why this group](a.md#study)\n")
        self.write(self.repositories / "a.md", "# Study")
        before = self.scan_report()
        page.write_text("[Who took part](a.md#study)\n")
        after = self.scan_report()
        delta = vault.compare(before, after)
        out = io.StringIO()
        with redirect_stdout(out):
            vault.summarize(dict(after, comparison=delta))
        self.assertIn("before 2:", out.getvalue())
        self.assertIn("Why this group", out.getvalue())
        self.assertIn("after 1:", out.getvalue())
        for change in (dict(rule_version="old"), dict(readers=[]), dict(readers_complete=False),
                       dict(coverage=[]), dict(integrity=None)):
            self.assertFalse(vault.compare(dict(before, **change), after)["comparable"])

    def test_summary_prioritises_new_faults_and_groups_unchanged_passages(self):
        page = self.write(self.repositories / "study.md", "# Study\nOne")
        for name in ("a", "b"):
            self.write(self.repositories / (name + ".md"), "[same reader](study.md)")
        before = self.scan_report()
        page.write_text("# Study\nTwo\n[bad](lost.md)")
        after = self.scan_report()
        after["comparison"] = vault.compare(before, after)
        out = io.StringIO()
        with redirect_stdout(out):
            vault.summarize(after)
        self.assertLess(out.getvalue().index("missing-target"), out.getvalue().index("2 references"))
        self.assertNotIn("same reader", out.getvalue())
        self.assertEqual(len(after["comparison"]["reread"]), 2)

    def test_tag_preview_keeps_unselected_pages_and_specific_reasons(self):
        policy, _, _ = self.tag_policy()
        a = self.write(self.documents / "owner/Docs/one.md", "---\ntags: [wrong]\n---\n")
        b = self.write(self.documents / "owner/Docs/two.md",
                       "---\ntags: [other, design, engineering, unknown]\n---\n")
        findings = vault.plan_tags(policy, {a: "owner"}).findings
        self.assertIn((str(b), '["other", "owner"]'),
                      {(f.path, f.target) for f in findings if f.code == "subject-tag"})
        self.assertEqual({json.loads(f.target)[0] for f in vault.check(policy)
                          if f.code == "topic-tags" and f.path == str(b)}, {"limit", "unknown"})

    def test_only_used_definitions_introduce_pages(self):
        source = self.write(self.documents / "README.md", "[here]: Doc.md\n")
        target = self.write(self.documents / "Doc.md", "[back](README.md)")
        self.assertIn("unreachable", self.codes())
        self.assertEqual(len(vault.incoming_links(self.policy, target)[0]), 1)
        for use in ("[Label][Here]", "[Here][]", "[Here]"):
            source.write_text(use + "\n\n[here]: Doc.md\n[here]: unused.md\n")
            self.assertNotIn("unreachable", self.codes())
            reader = next(row for row in self.scan_report()["readers"] if row["path"] == str(source))
            self.assertEqual(reader["passage"], use)
        source.write_text("\x60[here]\x60\n\n[here]: Doc.md\n")
        self.assertIn("unreachable", self.codes())

    def test_publication_selector_and_anchor_forms(self):
        root = self.documents / "site"
        self.policy.site_roots = (root,)
        self.write(self.documents / "README.md", "Private")
        self.write(root / "a.MARKDOWN", '+++\n[content]\nid="content:a"\n+++\n'
                   '# Example {#other}\n# Title {#"café" .wide}\n[private](../README.md)\n')
        self.write(root / "b.Landing.YaML", 'content:\n  id: content:b\n\n# Editorial state\n  lifecycle: "draft"\n'
                   'sections:\n  - body: |\n      [private](../README.md)\n')
        self.write(root / "check.ipynb", "{}")
        self.write(root / "guide.md", "[a](id:content:missing) [b](site:example.test/guide/)\n"
                   "[[id:content:%61#caf%C3%A9|accent]] [[id:content:a#other|ok]]\n"
                   "[[id:content:a#example|wrong]] [[id:content:%2561|double]] [[id:content:b|draft]]\n")
        findings = vault.check(self.policy, suggest_moves=False)
        self.assertEqual(sum(f.code == "public-local-link" for f in findings), 2)
        self.assertEqual(sum(f.code == "publication-reference" for f in findings), 2)
        self.assertEqual([f.target for f in findings if f.code == "publication-id"], ["id:content:%2561"])
        self.assertEqual([f.target for f in findings if f.code == "publication-heading"], ["id:content:a#example"])
        self.assertTrue(any(f.code == "publication-state" for f in findings))
        self.assertTrue(any(f.code == "publication-notebook" and f.review for f in findings))

    def test_heading_change_in_an_untouched_reader(self):
        self.write(self.documents / "README.md", "[why](target.md#why)\n")
        target = self.write(self.documents / "target.md", "# Why\n[up](README.md)\n")
        self.assertNotIn("missing-heading", self.codes())
        target.write_text("---\nupdated: 2026-12-20\n---\n# Who\n[up](README.md)\n")
        self.assertIn("missing-heading", self.codes())
        self.assertEqual(vault.heading_ids(target.read_text()), {"who"})

    def test_site_sources_and_public_repository_routes_are_distinct(self):
        root = self.documents / "writing"
        self.write(self.documents / "README.md", "Private")
        self.policy.site_roots = (root,)
        source = self.write(root / "page.md", '+++\n[content]\nid="content:page"\n[[images]]\n+++\n'
                            '[[id:content:target#why\\|next]] [policy](/privacy/)\n'
                            '[[site:example.org/test/|test]] https://example.org/home/notes\n')
        self.write(root / "target.md", '+++\n[content]\nid="content:target"\n+++\n# Why\n')
        self.assertEqual(self.codes(), {"publication-output"})
        self.assertTrue(all(f.review for f in vault.check(self.policy)))
        source.write_text('[[id:content:gone|label]] [[id:content:target#lost|text]]\n'
                          '[escape](../README.md) [leak](file:///home/example/a)\n')
        self.policy.protected = (root,)
        self.assertTrue({"publication-id", "publication-heading", "public-local-link",
                         "public-private-path"} <= self.codes(suggest_moves=False))
        self.policy.site_roots, self.policy.public_roots = (), (root,)
        source.write_text("[policy](/privacy/)\n")
        self.assertIn("public-local-link", self.codes(suggest_moves=False))

    def test_evidence_is_exact_and_cannot_hide_public_or_new_breaks(self):
        from hashlib import sha256
        root = self.documents / "batch"
        page = self.write(root / "past.md", "[old](missing.md)\n")
        self.policy.evidence = {page: sha256(page.read_bytes()).hexdigest()}
        self.write(self.documents / "README.md", "[review](batch/past.md)\n")
        results = vault.check(self.policy, suggest_moves=False)
        self.assertEqual({(r.code, r.review) for r in results},
                         {("recovery", True), ("missing-target", False)})
        other = self.write(root / "later.md", page.read_text())
        self.assertTrue(any(not r.review and r.path == str(other) for r in vault.check(self.policy, suggest_moves=False)))
        page.write_text("[new](../README.md)\n[lost](new.md)")
        self.assertIn("evidence-error", self.codes(suggest_moves=False))
        self.assertFalse(self.policy.can_write(page))
        self.policy.site_roots = (root,)
        self.assertIn("public-local-link", self.codes(suggest_moves=False))

    def test_work_keeps_direction_and_never_becomes_a_repair_target(self):
        area = self.documents / "work"
        self.policy.working_areas = (area,)
        source = self.write(area / "draft.md", "[lost](../lost.md)")
        self.assertTrue(all(f.review and f.role == "working" for f in vault.check(self.policy, suggest_moves=False)))
        self.write(self.documents / "README.md", "[draft](work/draft.md)")
        self.assertIn("working-link", {f.code for f in vault.check(self.policy, suggest_moves=False) if not f.review})
        links, _ = vault.incoming_links(self.policy, self.documents / "lost.md")
        self.assertEqual([(l.path, l.protected) for l in links], [(str(source), True)])
        new = self.write(self.documents / "new.md", "# New")
        self.assertTrue(vault.plan_relink(self.policy, self.documents / "lost.md", new).findings)

    def test_problem_tags_are_independent_and_cannot_be_subjects(self):
        policy, standard, graph = self.tag_policy()
        standard.write_text(standard.read_text() + "| "+chr(96)+"problem"+chr(96)+" | drift, replay |\n")
        page = self.write(self.documents / "owner/Docs/Case.md",
                          "---\ntags: [other, problem/drift, engineering/code, design, problem/replay]\n---\n")
        original = json.loads(graph.read_text())
        original["colorGroups"][0]["query"] += " -tag:#problem"
        graph.write_text(json.dumps(original))
        plan = vault.plan_tags(policy, {page: "owner"})
        vault.apply_relink(policy, plan)
        self.assertEqual(vault.metadata(page.read_text())["tags"],
                         ["owner", "problem/drift", "engineering/code", "design", "problem/replay"])
        self.assertNotIn("-tag:#problem", graph.read_text())
        self.assertEqual(vault.plan_tags(policy).changes, [])
        with self.assertRaises(ValueError):
            vault.set_subject(page.read_text(), "problem/replay", ())
        policy = vault.Policy(policy.roots, policy.vaults, topic_standard=standard)
        self.assertFalse({f.code for f in vault.check(policy)} & {"topic-tags", "problem-tags"})
        page.write_text("---\ntags: [owner, problem/unknown, problem/drift, problem/replay]\n---\n")
        self.assertEqual(sum(f.code == "problem-tags" for f in vault.check(policy)), 2)
        for palette in ({}, {"colorGroups": []}):
            graph.write_text(json.dumps(palette))
            policy.graphs = (graph,)
            self.assertTrue(vault.graph_plan(policy).findings)

    def test_changed_move_target_or_new_incoming_file_invalidates_plan(self):
        source = self.write(self.documents / "README.md", "[old](old.md)")
        new = self.write(self.documents / "new.md", "# New")
        old = self.documents / "old.md"
        plan = vault.plan_relink(self.policy, old, new)
        new.write_text("# Replacement")
        with self.assertRaises(ValueError):
            vault.apply_relink(self.policy, plan)
        plan = vault.plan_relink(self.policy, old, new)
        self.write(self.documents / "late.md", "[old](old.md)")
        with self.assertRaises(ValueError):
            vault.apply_relink(self.policy, plan)
        self.assertEqual(source.read_text(), "[old](old.md)")


    def test_link_still_opens_after_the_evidence_disappears(self):
        source = self.write(self.documents / "README.md", "[Who took part?](study.md#sample)")
        study = self.write(self.documents / "study.md", "# Sample\nAdults only.\n[home](README.md)")
        args = ["--root", str(self.documents), "--vault", str(self.documents), "--json", "check"]
        def scan(*extra):
            out = io.StringIO()
            with redirect_stdout(out):
                self.assertEqual(vault.main([*args, *extra]), 0)
            return json.loads(out.getvalue())
        before = self.write(self.root / "before.json", json.dumps(scan()))
        study.write_text("# Sample\n[home](README.md)")
        changes = scan("--against", str(before))["comparison"]
        self.assertFalse(changes["introduced"])
        self.assertEqual(changes["reread"][0]["before"][0]["passage"], source.read_text())
        self.assertEqual(changes["reread"][0]["after"][0]["fragment"], "sample")

    def test_moved_page_depends_on_the_asset_until_apply(self):
        new = self.write(self.documents / "sub/new.md", "[data](asset.txt)")
        asset = self.write(self.documents / "asset.txt", "a")
        old = self.documents / "old.md"
        plan = vault.plan_relink(self.policy, old, new)
        self.assertFalse(plan.findings)
        asset.unlink()
        with self.assertRaises(ValueError):
            vault.apply_relink(self.policy, plan)
        asset.symlink_to(new)
        with self.assertRaises(ValueError):
            vault.apply_relink(self.policy, plan)
        self.assertEqual(new.read_text(), "[data](asset.txt)")

    def test_unreadable_properties_do_not_resolve_an_alias(self):
        page = self.write(self.documents / "README.md", "---\naliases: [Shared]\n---\n")
        self.write(self.documents / "Shared.md", "Shared")
        first = self.scan_report()
        page.write_text("---\naliases: broken\n---\n")
        last = self.scan_report()
        delta = vault.compare(first, last)
        self.assertFalse(delta["comparable"])
        self.assertFalse(delta["resolved"])
        self.assertIn("shared-alias", {p["before"]["code"] for p in delta["unverified"] if "before" in p})

    def test_no_readme_cannot_hide_tags_and_pruned_scope_is_incomplete(self):
        self.write(self.documents / "page.md", "---\ntags: [one, problem/a, problem/b, problem/c]\n---\n")
        self.assertTrue({"missing-readme", "problem-tags"} <= self.codes())
        site = self.documents / "build"
        site.mkdir()
        policy = vault.Policy((self.documents,), site_roots=(site,))
        self.assertFalse(vault.check_report(policy, vault.check(policy))["complete"])
        with self.assertRaises(ValueError):
            vault.Policy((self.documents,), vaults=(site,), public_roots=(self.documents,))

    def test_living_reference_to_sealed_heading_and_template(self):
        root = self.documents / "Records"
        self.write(root / "work.md", "# Old")
        self.write(self.documents / "README.md", "[evidence](Records/work.md#lost)")
        template = self.write(root / "template.md", "[x](missing.md)")
        self.policy.templates = (template,)
        self.assertTrue({"missing-heading", "missing-target"} <= self.codes(suggest_moves=False))
        self.assertFalse(self.policy.can_write(template))

    def test_reference_labels_keep_their_positions(self):
        page = self.write(self.documents / "README.md", "[one][a] [two][b]")
        first = self.scan_report()
        page.write_text("[one][a] [two][c]")
        delta = vault.compare(first, self.scan_report())
        self.assertEqual(delta["introduced"][0]["after"]["column"], 10)
        self.assertEqual(delta["introduced"][0]["after"]["target"], "c")
        self.assertEqual(delta["resolved"][0]["before"]["target"], "b")

    def test_landing_body_routes_and_boundaries(self):
        private = self.write(self.documents / "README.md", "private")
        root = self.documents / "site"
        page = self.write(root / "home.landing.yml",
                          "content:\n  id: content:home\nsections:\n  - body: |\n"
                          "      # Welcome {#start}\n"
                          "      [x](../README.md) [go](#start) [next](/next/)\n"
                          "      [[id:content:home#start|home]] [[id:content:lost|lost]]\n"
                          "      "+chr(96)*3+"\n      [code](ignore.md)\n      "+chr(96)*3+"\n")
        policy = vault.Policy((self.documents,), site_roots=(root,))
        findings = vault.check(policy, suggest_moves=False)
        self.assertEqual({f.code for f in findings}, {"public-local-link", "publication-id", "publication-output"})
        self.assertEqual([f.target for f in findings if f.code == "publication-id"], ["id:content:lost"])
        incoming, _ = vault.incoming_links(policy, private)
        self.assertEqual([(r.line, r.column, r.protected) for r in incoming], [(6, 11, True)])
        original = page.read_text()
        for marker in ("|   ", "|2", "|+2  # retained", ">2-"):
            with self.subTest(marker=marker):
                page.write_text(original.replace("body: |", "body: " + marker))
                checks = vault.check(policy, suggest_moves=False)
                self.assertEqual([(f.line, f.code) for f in checks if not f.review],
                                 [(6, "public-local-link"), (7, "publication-id")])
        page.write_text(original.replace("{#start}", "{#end}"))
        self.assertTrue({"missing-heading", "publication-heading"} <= {f.code for f in vault.check(policy)})

    def test_component_and_literal_vault_headings(self):
        root = self.documents / "site"
        landing = self.write(root / "home.landing.yaml",
                             "content:\n  id: content:home\nsections:\n  - component: intro\n"
                             "    heading:\n      level: 2\n      text: The way home.\n"
                             "    body: |\n      [Jump](#the-way-home)\n")
        guide = self.write(self.documents / "README.md", "[route](Records/source.md#The%20route)")
        self.write(self.documents / "Records/source.md", "### The route")
        policy = vault.Policy((self.documents,), vaults=(self.documents,), site_roots=(root,))
        result = vault.check(policy)
        self.assertTrue(all(f.review for f in result))
        self.assertIn("heading-format", {f.code for f in result})
        landing.write_text(landing.read_text().replace("The way home.", "A new heading"))
        guide.write_text("[route](Records/source.md#Old%20route)")
        self.assertEqual({f.path for f in vault.check(policy) if f.code == "missing-heading"},
                         {str(guide), str(landing)})

    def test_public_autolink_and_site_only_markdown_rule(self):
        root = self.documents / "site"
        self.write(root / "README.md", "<obsidian://open?file=example> [a](other%2Emd)")
        self.write(root / "other.md", "Other")
        for role in ("public_roots", "site_roots"):
            policy = vault.Policy((root,), **{role: (root,)})
            codes = {f.code for f in vault.check(policy)}
            self.assertIn("public-local-link", codes)
            self.assertEqual("publication-reference" in codes, role == "site_roots")

    def test_publisher_sources_include_landings_notes_and_derived_ids(self):
        root = self.documents / "publication"
        page = self.write(root / "index.md", '+++\n[content]\nid="content:a"\n+++\n'
                          '# Reader’s guide\n[[id:content:a#reader-s-guide|guide]]\n'
                          '[[id:content:a#gazette-notes-example|why]]\n'
                          '[[id:content:home|home]] [[id:content:notice|notice]]\n')
        self.write(root / "index.landing.yaml", "content:\n  id: content:home\n  lifecycle: published\n")
        note = self.write(root / "notes.md", "## Example\n")
        policy = vault.Policy((self.documents,), site_roots=(root,), generated_ids={"content:notice": page, "content:other": page})
        self.assertEqual({f.code for f in vault.check(policy)}, {"publication-output"})
        note.write_text("# Renamed")
        self.assertIn("publication-heading", {f.code for f in vault.check(policy)})
        policy.generated_ids.clear()
        self.assertIn("publication-id", {f.code for f in vault.check(policy)})

    def test_alias_collision_is_a_pair_and_the_other_end_can_change(self):
        self.write(self.documents / "README.md", "---\naliases: [First, Next]\n---\n")
        other = self.write(self.documents / "First.md", "One")
        before = self.scan_report()
        other.rename(self.documents / "Next.md")
        result = vault.compare(before, self.scan_report())
        self.assertEqual(sum(x["after"]["code"] == "shared-alias" for x in result["introduced"]), 1)
        self.assertEqual(sum(x["before"]["code"] == "shared-alias" for x in result["resolved"]), 1)

    def test_private_paths_are_decided_at_the_destination(self):
        self.write(self.documents / "README.md", "[/home/example](#here)\n# Here\n")
        self.assertNotIn("absolute-path", self.codes())
        self.write(self.documents / "README.md", "[bad](file:///home/example/doc.md)")
        self.assertIn("absolute-path", self.codes())

    def test_template_checks_links_and_site_boundary_follows_symlinks(self):
        template = self.write(self.documents / "New.md", "[missing](gone.md)")
        self.policy.templates = (template,)
        self.assertEqual(self.codes(suggest_moves=False), {"missing-target"})
        root = self.documents / "public"
        self.write(root / "index.md", "[link](alias.md)")
        (root / "alias.md").symlink_to(template)
        self.policy.public_roots = (root,)
        self.assertIn("linked-target", {f.code for f in vault.check(self.policy, suggest_moves=False) if not f.review})


if __name__ == "__main__":
    unittest.main()
