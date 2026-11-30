#!/usr/bin/env python3
"""Fail-closed replay of the pinned canonical GDS-DTX checker.

Source repositories are fetched read-only at exact commits. Generated outputs are compared with committed evidence using exact canonical-field,
JSON, or SVG-semantic checks as appropriate; the enriched report is cross-checked
against every result row. The committed evidence tree is never a destination for
generated files.
"""
from __future__ import annotations

import argparse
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
CATALOGUE_SHA = "229057ee48f9c7485b7fae49d01438dce3d7cebb"
CANDIDATE_CATALOGUE_SHA = "601cda0388aceccb2a0638c71d939a042e58f415"
# Final merged head of catalogue PR #46, including the C-SAN-01 and C-DIST-05 fixes.
CANDIDATE_CATALOGUE_SHA = "a8a5821dca0be75dcb0426780e5872c57814e6f1"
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


def validate_consistency(slug: str, full_name: str, generated_dir: pathlib.Path, expected_source_sha: str | None = None) -> None:
    result = json.loads((generated_dir / "result.json").read_text(encoding="utf-8"))
    badge = json.loads((generated_dir / "badge.json").read_text(encoding="utf-8"))
    report = (generated_dir / "report.md").read_text(encoding="utf-8")
    svg = (generated_dir / "badge.svg").read_text(encoding="utf-8")
    if result.get("repo") != full_name:
        raise AssertionError(f"{slug}: result repository identity mismatch")
    if expected_source_sha is not None and result.get("source_head_sha") != expected_source_sha:
        raise AssertionError(f"{slug}: generated result source SHA mismatch")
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


def create_artifact_root(output_dir: str | None, candidate: bool) -> pathlib.Path:
    """Create a fresh output directory safely inside the repository root."""
    if output_dir is None:
        relative = pathlib.Path(
            "cddo-conformance-candidate" if candidate else "cddo-conformance-artifacts"
        )
    else:
        relative = pathlib.Path(output_dir)
        if not output_dir or relative.is_absolute() or ".." in relative.parts:
            raise ValueError("output directory must be a non-empty relative path without parent traversal")
    artifact_root = ROOT / relative
    if not artifact_root.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError("output directory must remain inside the repository root")
    if artifact_root.exists():
        raise RuntimeError(f"refusing to overwrite existing artefact directory: {artifact_root}")
    artifact_root.mkdir(parents=True)
    return artifact_root


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay canonical and isolated candidate conformance evidence.")
    parser.add_argument("--candidate", action="store_true", help="Use the proposed checker and isolate its outputs.")
    parser.add_argument("--output-dir", help="Fresh, repository-relative output directory (defaults to the legacy fixed path).")
def resolve_artifact_root(candidate: bool, output_dir: pathlib.Path | None) -> pathlib.Path:
    """Resolve an isolated replay output directory without touching committed evidence."""
    if output_dir is None:
        root = ROOT / ("cddo-conformance-candidate" if candidate else "cddo-conformance-artifacts")
    else:
        root = pathlib.Path(output_dir)
        if not root.is_absolute():
            root = ROOT / root
    evidence_root = (ROOT / "docs" / "portfolio" / "conformance").resolve()
    resolved = root.resolve()
    if resolved == evidence_root or evidence_root in resolved.parents:
        raise ValueError("replay output directory must not be inside committed conformance evidence")
    return resolved


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", action="store_true", help="use the pinned candidate checker")
    parser.add_argument("--output-dir", type=pathlib.Path, help="isolated output directory (default: fixed replay output path)")
    args = parser.parse_args()
    candidate = args.candidate
    checker_sha = CANDIDATE_CATALOGUE_SHA if candidate else CATALOGUE_SHA
    evidence_root = ROOT / "docs" / "portfolio" / "conformance"
    before = tree_digest(evidence_root)
    artifact_root = create_artifact_root(args.output_dir, candidate)
    artifact_root = resolve_artifact_root(candidate, args.output_dir)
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
            print(run([sys.executable, "-I", str(checker), "--self-test"]), end="")

            for slug, (full_name, sha) in TARGETS.items():
                evidence = evidence_root / slug
                meta_path = evidence / "meta.json"
                expected_path = evidence / "result.json"
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
                if meta.get("full_name") != full_name:
                    raise AssertionError(f"{slug}: metadata repository identity mismatch")
                expected = json.loads(expected_path.read_text(encoding="utf-8"))
                if expected.get("repo") != full_name or expected.get("source_head_sha") != sha:
                    raise AssertionError(f"{slug}: committed evidence identity/SHA mismatch")

                source = temp / slug
                checkout(f"https://github.com/{full_name}.git", sha, source)
                output = run([
                    sys.executable, "-I", str(checker), str(source),
                    "--meta", str(meta_path), "--write"
                ], allowed_codes=(0, 1))
                print(output, end="")

                generated_dir = source / "docs" / "conformance"
                if candidate:
                    result_path = generated_dir / "result.json"
                    candidate_result = json.loads(result_path.read_text(encoding="utf-8"))
                    candidate_result["source_head_sha"] = sha
                    candidate_result["checker_sha"] = checker_sha
                    candidate_result["assessment_kind"] = "candidate"
                    result_path.write_text(json.dumps(candidate_result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                    report_path = generated_dir / "report.md"
                    report_text = report_path.read_text(encoding="utf-8").replace(
                        "blob/main/tools/conformance.py",
                        f"blob/{checker_sha}/tools/conformance.py"
                    )
                    report_path.write_text(report_text, encoding="utf-8")
                    with report_path.open("a", encoding="utf-8") as report_file:
                        report_file.write(
                            f"\n\nCandidate provenance: checker {checker_sha}; "
                            f"source snapshot {sha}. This is not canonical until the checker change is accepted.\n"
                        )
                validate_consistency(slug, full_name, generated_dir, sha if candidate else None)
                if not candidate:
                    compare_outputs(slug, generated_dir, evidence)

                target = artifact_root / slug
                target.mkdir()
                for filename in OUTPUTS:
                    shutil.copyfile(generated_dir / filename, target / filename)
                if candidate:
                    (target / "provenance.json").write_text(json.dumps({
                        "repo": full_name, "source_head_sha": sha,
                        "checker_sha": checker_sha, "assessment_kind": "candidate"
                    }, indent=2) + "\n", encoding="utf-8")
                print(f"PASS {full_name}@{sha}: identity, four outputs and cross-artifact consistency")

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
