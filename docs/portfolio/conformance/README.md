# Three-repository GDS-DTX conformance results

**Date:** 28 November 2026  
**Framework:** `cyberdudeuk/github-repos-asset-catalogue/tools/conformance.py`  
**Baseline:** `alphagov/gds-way@7bc40fb` (25 November 2026)

| In-scope repository | Reproduced verdict | MUST met | SHOULD/CONSIDER passed | Report |
| --- | --- | ---: | ---: | --- |
| `co-cddo/MoG-Navigator` | **NOT READY** | 7/10 | 2/10 | [![readiness](mog-navigator/badge.svg)](mog-navigator/report.md) [Report](mog-navigator/report.md) · [JSON](mog-navigator/result.json) · [Metadata](mog-navigator/meta.json) · [Tree](mog-navigator/source-manifest.json) |
| `co-cddo/ocdo-data-foundations` | **NOT READY** | 5/10 | 3/10 | [![readiness](ocdo-data-foundations/badge.svg)](ocdo-data-foundations/report.md) [Report](ocdo-data-foundations/report.md) · [JSON](ocdo-data-foundations/result.json) · [Metadata](ocdo-data-foundations/meta.json) · [Tree](ocdo-data-foundations/source-manifest.json) |
| `co-cddo/ukgov-metadata-exchange-model` | **NOT READY** | 4/10 | 3/11 | [![readiness](ukgov-metadata-exchange-model/badge.svg)](ukgov-metadata-exchange-model/report.md) [Report](ukgov-metadata-exchange-model/report.md) · [JSON](ukgov-metadata-exchange-model/result.json) · [Metadata](ukgov-metadata-exchange-model/meta.json) · [Tree](ukgov-metadata-exchange-model/source-manifest.json) |

Each repository folder contains the 25-check Markdown report, checker-shaped result JSON, badge SVG/JSON, the metadata JSON used by the checker and a complete recursive source-tree manifest (path, mode, blob SHA and size). Each report includes evidence, migration-specific remediation and source-side execution steps.


**Assessment limitation / independent audit:** replay validates reproducibility, not semantic correctness. The checker has an independent audit with material concerns about release-note/known-issues coverage (SC-05), workflow permissions semantics (GA-02), trigger parsing (GA-03), regex security heuristics (GA-04–06), and output integrity coverage. Treat the repository verdicts as **provisional** until these are corrected, tested against false positives/negatives, and the three assessments recalculated. See [independent checker audit](checker-independent-audit-2026-11-28.md).

**Execution:** the canonical checker self-test and `--write` passed in [workflow run #46160267470](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46160267470) against full temporary clones pinned to the three source commits. All 25 checks and verdicts matched the committed JSON for all three repositories. The four canonical outputs per repository were uploaded as artifact `cddo-conformance-canonical-output` (artifact ID `15269515207`). Source branch creation was denied with HTTP 403, so the canonical files are not yet committed into the source repositories. No source repository was changed.

**Scope:** exactly the three repositories named above. No other `co-cddo` repository is included.


## Latest validation (30 November 2026)

The catalogue conformance remediation is now merged and its latest main-branch build passes C-DIST-01 through C-DIST-05. The canonical/candidate replay candidate pin and PR trigger have been corrected, but the first PR run exposed a collision with committed output directories. The isolated-output correction is in draft PR #74 and must pass a fresh replay before review; see [the validation update](replay-validation-update-2026-11-30.md) and the separate [replay-integrity gate](checker-independent-audit-2026-11-28.md).
