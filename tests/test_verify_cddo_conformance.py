"""Independent regression tests for the CDDO replay integrity guard."""
from __future__ import annotations

import importlib.util
import pathlib
import tempfile
import unittest
from unittest.mock import patch

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "tools" / "verify_cddo_conformance.py"
SPEC = importlib.util.spec_from_file_location("verify_cddo_conformance", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class ReplayIntegrityTests(unittest.TestCase):
    def make_outputs(self, root: pathlib.Path) -> None:
        (root / "result.json").write_text(
            '{"repo":"co-cddo/example","checks":{"SC-01":["PASS","README.md"]},"verdict":{"verdict":"NOT READY","must_met":2,"must_total":3}}',
            encoding="utf-8")
        (root / "badge.json").write_text(
            '{"message":"not ready · MUST 2/3"}', encoding="utf-8")
        (root / "badge.svg").write_text(
            '<svg aria-label="not ready · MUST 2/3">not ready · MUST 2/3</svg>',
            encoding="utf-8")
        (root / "report.md").write_text(
            "# co-cddo/example\nNOT READY — 2 of 3 applicable MUST checks met\n| SC-01 | MUST | README | PASS | README.md |",
            encoding="utf-8")

    def test_evidence_tree_digest_is_stable_and_detects_mutation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "report.md").write_text("original", encoding="utf-8")
            before = MODULE.tree_digest(root)
            self.assertEqual(before, MODULE.tree_digest(root))
            (root / "report.md").write_text("changed", encoding="utf-8")
            self.assertNotEqual(before, MODULE.tree_digest(root))

    def test_cross_artifact_consistency_rejects_conflicting_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self.make_outputs(root)
            MODULE.validate_consistency("example", "co-cddo/example", root)
            cases = {
                "report.md": ("| PASS |", "| FAIL |"),
                "badge.json": ("not ready · MUST 2/3", "ready · MUST 2/3"),
                "badge.svg": ("not ready · MUST 2/3", "ready · MUST 2/3"),
                "result.json": ('"co-cddo/example"', '"co-cddo/other"'),
            }
            for filename, (old, new) in cases.items():
                original = (root / filename).read_text(encoding="utf-8")
                (root / filename).write_text(original.replace(old, new), encoding="utf-8")
                with self.assertRaises(AssertionError, msg=filename):
                    MODULE.validate_consistency("example", "co-cddo/example", root)
                (root / filename).write_text(original, encoding="utf-8")

    def test_each_canonical_output_uses_its_declared_comparison(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            generated, committed = root / "generated", root / "committed"
            generated.mkdir()
            committed.mkdir()
            self.make_outputs(generated)
            self.make_outputs(committed)
            MODULE.compare_outputs("example", generated, committed)
            for filename in MODULE.OUTPUTS:
                if filename == "report.md":
                    continue  # checked semantically against every result row
                original = (generated / filename).read_bytes()
                (generated / filename).write_bytes(original + b" altered")
                with self.assertRaises((AssertionError, ValueError, MODULE.ET.ParseError)):
                    MODULE.compare_outputs("example", generated, committed)
                (generated / filename).write_bytes(original)

    def test_wrong_repository_identity_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self.make_outputs(root)
            with self.assertRaises(AssertionError):
                MODULE.validate_consistency("example", "co-cddo/other", root)

    def test_checkout_rejects_wrong_resolved_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = pathlib.Path(tmp) / "checkout"
            outputs = iter(("", "", "", "", "deadbeef\n"))
            with patch.object(MODULE, "run", side_effect=lambda *a, **k: next(outputs)):
                with self.assertRaisesRegex(AssertionError, "checkout SHA mismatch"):
                    MODULE.checkout("https://example.invalid/repo.git", "a" * 40, destination)

    def test_custom_output_root_is_created_inside_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            with patch.object(MODULE, "ROOT", root):
                output = MODULE.create_artifact_root("runs/123/canonical", False)
            self.assertTrue(output.is_dir())
            self.assertEqual(output.resolve(), (root / "runs/123/canonical").resolve())
            self.assertFalse((root / "cddo-conformance-artifacts").exists())

    def test_default_output_roots_remain_distinct(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            with patch.object(MODULE, "ROOT", root):
                canonical = MODULE.create_artifact_root(None, False)
                candidate = MODULE.create_artifact_root(None, True)
            self.assertEqual(canonical.name, "cddo-conformance-artifacts")
            self.assertEqual(candidate.name, "cddo-conformance-candidate")
            self.assertTrue(canonical.is_dir() and candidate.is_dir())

    def test_output_root_refuses_traversal_and_absolute_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            with patch.object(MODULE, "ROOT", root):
                for unsafe in ("../outside", str(root / "absolute")):
                    with self.subTest(path=unsafe):
                        with self.assertRaises(ValueError):
                            MODULE.create_artifact_root(unsafe, False)
            self.assertFalse((root.parent / "outside").exists())

    def test_output_root_refuses_existing_directory_without_overwriting(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            existing = root / "runs" / "123"
            existing.mkdir(parents=True)
            sentinel = existing / "keep.txt"
            sentinel.write_text("do not overwrite", encoding="utf-8")
            with patch.object(MODULE, "ROOT", root):
                with self.assertRaisesRegex(RuntimeError, "refusing to overwrite"):
                    MODULE.create_artifact_root("runs/123", False)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "do not overwrite")


if __name__ == "__main__":
    unittest.main()
