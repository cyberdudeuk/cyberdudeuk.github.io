#!/usr/bin/env python3
"""Fail-closed replay of the pinned canonical GDS-DTX checker.

Source repositories are fetched read-only at exact commits. Generated outputs are compared with committed evidence using exact canonical-field,
JSON, or SVG-semantic checks as appropriate; the enriched report is cross-checked
against every result row. The committed evidence tree is never a destination for
generated files.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
CATALOGUE = "https://github.com/cyberdudeuk/github-repos-asset-catalogue.git"
CATALOGUE_SHA = "e6675462244df5d6e3a036afafa5f4553a349644"
CANDIDATE_CATALOGUE_SHA = "601cda0388aceccb2a0638c71d939a042e58f415"
CANONICAL_CHECKER_FILE_BLOB_SHA = "0d859ba7118f3f7042c3c37864f6328eb0ef8c3e"
TARGETS = {
    "mog-navigator": ("co-cddo/MoG-Navigator", "fefdc8e98d2f7e58e95483f505dc1046bec6482e"),
    "ocdo-data-foundations": ("co-cddo/ocdo-data-foundations", "39a05f88e554884a9ab6a1975d26114f6e93c3e4"),
    "ukgov-metadata-exchange-model": ("co-cddo/ukgov-metadata-exchange-model", "3e6c6f5eb6dda6e90ca956d0273f3698fd584212"),
}
OUTPUTS = ("report.md", "result.json", "badge.svg", "badge.json")


def run(args: list[str], *, cwd: pathlib.Path | None = None,
        allowed_codes: tuple[int, ...] = (0,)) -> str:
    result = subprocess.run(args, cwd=cwd, check=False, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode not in allowed_codes:
        sys.stderr.write(result.stdout)
        raise subprocess.CalledProcessError(result.returncode, args, output=result.stdout)
    return result.stdout


def checkout(url: str, sha: str, destination: pathlib.Path) -> None:
    destination.mkdir(parents=True)
    run(["git", "init", str(destination)])
    run(["git", "-C", str(destination), "remote", "add", "origin", url])
    run(["git", "-C", str(destination), "fetch", "--depth=1", "origin", sha])
    run(["git", "-C", str(destination), "checkout", "--detach", "FETCH_HEAD"])
    actual = run(["git", "-C", str(destination), "rev-parse", "HEAD"]).strip()
    if actual != sha:
        raise AssertionError(f"checkout SHA mismatch: expected {sha}, got {actual}")


def tree_digest(root: pathlib.Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        digest.update(path.relative_to(root).as_posix().encode())
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def source_tree_entries(source: pathlib.Path) -> list[dict]:
    """Return a complete, sorted Git tree snapshot (paths, modes, SHAs, blob sizes)."""
    output = run([
        "git", "-C", str(source), "ls-tree", "-r", "-t", "-l", "--full-tree", "-z", "HEAD"
    ])
    entries = []
    for record in output.split("\0"):
        if not record:
            continue
        metadata, path = record.split("\t", 1)
        mode, kind, sha, size = metadata.split(" ", 3)
        entries.append({
            "path": path,
            "type": kind,
            "mode": mode,
            "sha": sha,
            "size": None if size == "-" else int(size),
        })
    return sorted(entries, key=lambda item: item["path"])


def verify_source_manifest(full_name: str, expected_sha: str, source: pathlib.Path,
                          manifest_path: pathlib.Path) -> int:
    """Fail closed unless the committed manifest exactly describes the pinned checkout."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("repository") != full_name:
        raise AssertionError(f"{full_name}: source manifest repository mismatch")
    if manifest.get("head_sha") != expected_sha:
        raise AssertionError(f"{full_name}: source manifest HEAD mismatch")
    if manifest.get("truncated") is not False:
        raise AssertionError(f"{full_name}: source manifest is marked truncated or incomplete")
    expected = manifest.get("files")
    if not isinstance(expected, list):
        raise AssertionError(f"{full_name}: source manifest has no files list")
    paths = [entry.get("path") for entry in expected if isinstance(entry, dict)]
    if len(paths) != len(expected) or len(paths) != len(set(paths)):
        raise AssertionError(f"{full_name}: source manifest has malformed or duplicate entries")
    if expected != sorted(expected, key=lambda item: item["path"]):
        raise AssertionError(f"{full_name}: source manifest entries are not sorted")
    actual = source_tree_entries(source)
    if actual != expected:
        raise AssertionError(f"{full_name}: source manifest differs from the pinned Git tree")
    return len(actual)


def provenance_line(checker_sha: str, checker_blob_sha: str, source_sha: str,
                   assessment_kind: str) -> str:
    return (f"{assessment_kind.capitalize()} provenance: checker commit {checker_sha}; "
            f"checker file blob {checker_blob_sha}; source snapshot {source_sha}.")


def annotate_provenance(generated_dir: pathlib.Path, checker_sha: str, checker_blob_sha: str,
                       source_sha: str, assessment_kind: str) -> None:
    result_path = generated_dir / "result.json"
    result = json.loads(result_path.read_text(encoding="utf-8"))
    result.update({
        "source_head_sha": source_sha,
        "checker_sha": checker_sha,
        "checker_file_blob_sha": checker_blob_sha,
        "assessment_kind": assessment_kind,
    })
    result_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    report_path = generated_dir / "report.md"
    report = report_path.read_text(encoding="utf-8")
    report = re.sub(
        r"blob/(?:main|[0-9a-f]{40})/tools/conformance\.py",
        f"blob/{checker_sha}/tools/conformance.py",
        report,
    )
    report += "\n\n" + provenance_line(checker_sha, checker_blob_sha, source_sha, assessment_kind) + "\n"
    report_path.write_text(report, encoding="utf-8")


def validate_consistency(slug: str, full_name: str, generated_dir: pathlib.Path,
                        expected_source_sha: str, expected_checker_sha: str,
                        expected_checker_blob_sha: str, assessment_kind: str) -> None:
    result = json.loads((generated_dir / "result.json").read_text(encoding="utf-8"))
    badge = json.loads((generated_dir / "badge.json").read_text(encoding="utf-8"))
    report = (generated_dir / "report.md").read_text(encoding="utf-8")
    svg = (generated_dir / "badge.svg").read_text(encoding="utf-8")
    if result.get("repo") != full_name:
        raise AssertionError(f"{slug}: result repository identity mismatch")
    provenance = {
        "source_head_sha": expected_source_sha,
        "checker_sha": expected_checker_sha,
        "checker_file_blob_sha": expected_checker_blob_sha,
        "assessment_kind": assessment_kind,
    }
    for field, expected_value in provenance.items():
        if result.get(field) != expected_value:
            raise AssertionError(f"{slug}: result {field} provenance mismatch")
    if provenance_line(expected_checker_sha, expected_checker_blob_sha, expected_source_sha,
                     assessment_kind) not in report:
        raise AssertionError(f"{slug}: report provenance mismatch")
    verdict = result.get("verdict", {})
    status = verdict.get("verdict")
    must_met, must_total = verdict.get("must_met"), verdict.get("must_total")
    if not isinstance(status, str) or not isinstance(must_met, int) or not isinstance(must_total, int):
        raise AssertionError(f"{slug}: malformed verdict")
    if status not in report or f"{must_met} of {must_total}" not in report:
        raise AssertionError(f"{slug}: report and result.json disagree")
    message = badge.get("message", "")
    if status.lower() not in message.lower() or f"MUST {must_met}/{must_total}" not in message:
        raise AssertionError(f"{slug}: badge.json and result.json disagree")
    if message not in svg or full_name not in report:
        raise AssertionError(f"{slug}: SVG/report identity or badge mismatch")
    reported_checks = {}
    for line in report.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[0] in result.get("checks", {}):
            reported_checks[cells[0]] = cells[3]
    expected_checks = {key: value[0] for key, value in result.get("checks", {}).items()}
    if reported_checks != expected_checks:
        raise AssertionError(f"{slug}: report check rows differ from result.json")


def compare_outputs(slug: str, generated_dir: pathlib.Path, committed_dir: pathlib.Path) -> None:
    for filename in OUTPUTS:
        generated = generated_dir / filename
        committed = committed_dir / filename
        if not generated.is_file() or not committed.is_file():
            raise AssertionError(f"{slug}: missing output {filename}")
        if filename == "report.md":
            # The portfolio report is deliberately richer than the checker's
            # stock report. validate_consistency compares every check/status.
            continue
        if filename == "result.json":
            generated_result = json.loads(generated.read_text(encoding="utf-8"))
            committed_result = json.loads(committed.read_text(encoding="utf-8"))
            canonical_keys = ("repo", "checks", "verdict")
            if any(generated_result.get(key) != committed_result.get(key) for key in canonical_keys):
                raise AssertionError(f"{slug}: canonical result fields differ")
            continue
        if filename == "badge.json":
            generated_badge = json.loads(generated.read_text(encoding="utf-8"))
            committed_badge = json.loads(committed.read_text(encoding="utf-8"))
            if generated_badge != committed_badge:
                raise AssertionError(f"{slug}: canonical badge data differs")
            continue
        if filename == "badge.svg":
            def signature(path: pathlib.Path) -> tuple:
                root = ET.parse(path).getroot()
                ns = {"svg": "http://www.w3.org/2000/svg"}
                return (
                    root.attrib.get("role"), root.attrib.get("aria-label"),
                    root.findtext("svg:title", namespaces=ns),
                    tuple(node.attrib.get("fill") for node in root.findall("svg:rect", ns)),
                    tuple((node.text or "") for node in root.findall(".//svg:text", ns)),
                )
            if signature(generated) != signature(committed):
                raise AssertionError(f"{slug}: canonical badge SVG semantics differ")
            continue


def main() -> int:
    candidate = "--candidate" in sys.argv[1:]
    unknown = [arg for arg in sys.argv[1:] if arg != "--candidate"]
    if unknown:
        raise SystemExit(f"unknown arguments: {unknown}")
    checker_sha = CANDIDATE_CATALOGUE_SHA if candidate else CATALOGUE_SHA
    evidence_root = ROOT / "docs" / "portfolio" / "conformance"
    before = tree_digest(evidence_root)
    artifact_root = ROOT / ("cddo-conformance-candidate" if candidate else "cddo-conformance-artifacts")
    if artifact_root.exists():
        raise RuntimeError(f"refusing to overwrite existing artefact directory: {artifact_root}")
    artifact_root.mkdir()

    try:
        with tempfile.TemporaryDirectory(prefix="gds-dtx-conformance-") as tmp:
            temp = pathlib.Path(tmp)
            catalogue = temp / "catalogue"
            checkout(CATALOGUE, checker_sha, catalogue)
            checker = catalogue / "tools" / "conformance.py"
            if not checker.is_file():
                raise RuntimeError("Pinned catalogue commit lacks tools/conformance.py")
            checker_blob_sha = run([
                "git", "-C", str(catalogue), "rev-parse", "HEAD:tools/conformance.py"
            ]).strip()
            if not candidate and checker_blob_sha != CANONICAL_CHECKER_FILE_BLOB_SHA:
                raise AssertionError("canonical checker file blob SHA mismatch")
            print(run([sys.executable, "-I", str(checker), "--self-test"]), end="")

            for slug, (full_name, sha) in TARGETS.items():
                evidence = evidence_root / slug
                meta_path = evidence / "meta.json"
                expected_path = evidence / "result.json"
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
                if meta.get("full_name") != full_name:
                    raise AssertionError(f"{slug}: metadata repository identity mismatch")
                expected = json.loads(expected_path.read_text(encoding="utf-8"))
                if (expected.get("repo") != full_name or expected.get("source_head_sha") != sha
                        or expected.get("checker_sha") != CATALOGUE_SHA
                        or expected.get("checker_file_blob_sha") != CANONICAL_CHECKER_FILE_BLOB_SHA
                        or expected.get("assessment_kind") != "canonical"):
                    raise AssertionError(f"{slug}: committed evidence identity or canonical provenance mismatch")

                source = temp / slug
                checkout(f"https://github.com/{full_name}.git", sha, source)
                manifest_count = verify_source_manifest(
                    full_name, sha, source, evidence / "source-manifest.json"
                )
                print(f"PASS {full_name}@{sha}: source manifest matches {manifest_count} Git tree entries")
                output = run([
                    sys.executable, "-I", str(checker), str(source),
                    "--meta", str(meta_path), "--write"
                ], allowed_codes=(0, 1))
                print(output, end="")

                generated_dir = source / "docs" / "conformance"
                assessment_kind = "candidate" if candidate else "canonical"
                annotate_provenance(generated_dir, checker_sha, checker_blob_sha, sha, assessment_kind)
                validate_consistency(
                    slug, full_name, generated_dir, sha, checker_sha, checker_blob_sha, assessment_kind
                )
                if not candidate:
                    compare_outputs(slug, generated_dir, evidence)

                target = artifact_root / slug
                target.mkdir()
                for filename in OUTPUTS:
                    shutil.copyfile(generated_dir / filename, target / filename)
                (target / "provenance.json").write_text(json.dumps({
                    "repo": full_name, "source_head_sha": sha,
                    "checker_sha": checker_sha, "checker_file_blob_sha": checker_blob_sha,
                    "assessment_kind": assessment_kind
                }, indent=2) + "\n", encoding="utf-8")
                print(f"PASS {full_name}@{sha}: identity, source tree, provenance, four outputs and cross-artifact consistency")

        if tree_digest(evidence_root) != before:
            raise AssertionError("committed conformance evidence tree changed during replay")
        label = "candidate" if candidate else "canonical"
        print(f"PASS all three {label} snapshots using checker {checker_sha}; committed evidence tree unchanged")
        return 0
    except Exception:
        shutil.rmtree(artifact_root, ignore_errors=True)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
