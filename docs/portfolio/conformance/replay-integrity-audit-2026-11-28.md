# Independent replay-harness audit — 28 November 2026

## Scope and method

Reviewed the actual pinned replay script `tools/verify_cddo_conformance.py` (blob `5f5260b7126c520bc430812b1b13b667fe4697ea`) and workflow `.github/workflows/cddo-conformance-replay.yml` (blob `081abf3d2a29817146df049c5a0b838168ca524a`) at PR #67 head `213e5f01cde83134880b5d525a440c530e9acec3`. This is a code review, not an execution test.

## Confirmed findings

### RPL-01 — generated output copied before comparison (HIGH)

The verifier generates checker outputs inside each temporary source clone, then copies `report.md`, `result.json`, `badge.svg`, and `badge.json` into the evidence tree's `canonical-output/` directory **before** comparing generated results with committed evidence. The script creates that directory and overwrites files in it during the replay. This mutates the checked-out portfolio tree, which undermines the claim that replay is read-only and can overwrite previously preserved canonical artifacts before validation.

**Required fix:** generate into an isolated staging directory; do not write into the evidence tree before comparison succeeds. Treat expected artifacts as immutable inputs. After successful validation, publish generated artifacts to a separate CI artifact staging directory only.

### RPL-02 — only result checks and verdict compared (HIGH)

The script parses generated `result.json` and compares only `repo`, `checks`, and `verdict`. It does not compare report Markdown, badge SVG or badge JSON against their committed expected versions. It also does not validate internal consistency across report, JSON, badge metadata and SVG. The upload step is therefore an artifact of replay, not evidence that all four outputs are canonical/reproducible.

**Required fix:** compare all four output files byte-for-byte or by SHA-256 digest against committed expected files; additionally parse result/badge JSON and cross-check totals/status/message/colour with report and SVG. Record digest and size per output. Fail on missing/extra output files.

### RPL-03 — pinned checkout verification not explicit (MEDIUM)

The checkout function fetches a SHA and checks out `FETCH_HEAD` detached, but it does not explicitly assert that `git rev-parse HEAD` equals the requested SHA after checkout. Git normally resolves this correctly, but an explicit assertion is desirable evidence and guards future script changes.

### RPL-04 — metadata and source identity check after generation (MEDIUM)

The source `full_name` check and metadata `full_name` comparison happen after generation and output copy. Validation should occur before output is generated/published, and mismatches should not create evidence artifacts.

### RPL-05 — no clean-tree or staging guard (MEDIUM)

The script does not confirm that the evidence working tree is unchanged after replay, nor that artifact output is confined to an ephemeral staging path. The intended mutation is the `canonical-output/` copy, so the current harness cannot demonstrate read-only operation.

## Required regression tests

- Evidence tree remains byte-identical after successful replay and after each failure mode.
- Missing expected artifact fails before publication.
- Report/result/badge JSON/badge SVG mismatch each independently fails.
- Internally inconsistent status counts, badge label/message/colour or SVG text fails.
- Repo identity and metadata mismatch fail before output is written.
- Checked-out commit SHA is explicitly verified.
- Artifact staging contains exactly expected generated outputs and is separate from evidence.
- Failure cleans staging and leaves canonical inputs untouched.

## Disposition

These defects are confirmed by static inspection of the pinned source. The replay has not been executed as part of this audit. The proposed remediation is not implemented or tested here; the existing CI replay's prior success must not be interpreted as proving artifact integrity or immutability.