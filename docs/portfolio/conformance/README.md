# Three-repository GDS-DTX conformance results

**Updated:** 7 December 2026  
**Scope:** exactly **co-cddo/MoG-Navigator**, **co-cddo/ocdo-data-foundations**, and **co-cddo/ukgov-metadata-exchange-model**.

The 28 November reports remain frozen canonical evidence. The replay runs canonical and remediated candidate checkers against exact pinned source snapshots. Candidate scores are review-only until checker adoption is formally reviewed.

| Repository | Canonical MUST | Candidate MUST (PR46 checker) | Candidate FAIL | Candidate MANUAL | Candidate SHOULD |
|---|---:|---:|---|---|---:|
| MoG-Navigator | 7/10 | 6/10 | SC-03, SC-04 | SC-05, GA-04 | 1/10 |
| OCDO Data Foundations | 5/10 | 5/10 | SC-01, SC-03, SC-04 | SC-05, GA-02 | 2/10 |
| UK Gov Metadata Exchange Model | 4/10 | 4/10 | SC-04, GA-01, GA-03 | SC-03, SC-05, GA-02 | 3/11 |

**All three candidate assessments remain NOT READY.** Candidate MANUAL statuses are not a PASS and do not make the repos migration-ready.

## Latest replay and portfolio CI

- [Canonical/candidate replay #68](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783292): **PASS** for all three pinned source snapshots. Four-output consistency and source/checker provenance validated. [Artifact 15373068721](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783292/artifacts/15373068721) is retained through 30 December; the ZIP was not manually unpacked in this update.
- [Portfolio checks #46409783259](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783259): **PASS**, 26 checks/18 projects and 22 browser checks at 3 widths. Documentation kit [#46409783144](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783144), CodeQL [#46409783253](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783253) and Publish [#46409783294](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783294): **PASS**.
- [Catalogue main build #46594392078](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392078): **PASS**. C-DIST-01..05 all pass; C-DIST-05 matches 192 check lines. C-GIT-01 reads 516 files with no merge markers. C-SAN-01: 0 findings across 515 files and 17/17 planted negatives caught.
- Catalogue Documentation kit [#46594392111](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392111), Pages [#46594392118](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392118), and CodeQL [#46594392083](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392083): **PASS**.

See [the detailed 1 December review](replay-review-2026-12-01.md).

## Daily CI and source blocker checkpoint — 7 December 2026

[Full public-safe review](replay-review-2026-12-07.md) records latest PR #46/#67 and main CI evidence, inspected job steps, UK MEM failed-step logs, rights gates and owner actions.

- Catalogue main head `4cced4c8cfe74c2fad2fc58fb16a8252680a1241`: [Build #47662441659](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/47662441659), [Docs #47662441657](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/47662441657), [CodeQL #47662441784](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/47662441784) PASS; all 47 build steps PASS, including C-DIST-01..05.
- Portfolio main head `24f971d67c7f51da00d7f9afaad91ee7271b738e`: [Checks #47767841086](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/47767841086), [Docs #47767841002](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/47767841002), [CodeQL #47767840995](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/47767840995), [Publish #47767840994](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/47767840994) PASS; all site/unit/JS/lint/browser steps PASS.
- UK MEM main commit `4437a27b27fe0fb20bb51493d45b4c4858d2f32b`: Build/Test [#47373464609], Docker [#47373464625], Docs [#47373465116] FAIL on missing `gen-project` and Poetry root package install; CodeQL [#47373464684] PASS. Exact failure logs and proposed owner-authorized fix are in the linked review.
- Candidate replay remains 1 December; scores are not fresh and all three repositories remain NOT READY. Do not infer readiness from central CI success.

## Frozen canonical reports

- [MoG-Navigator](mog-navigator/report.md) · [JSON](mog-navigator/result.json) · [metadata](mog-navigator/meta.json) · [tree](mog-navigator/source-manifest.json)
- [OCDO Data Foundations](ocdo-data-foundations/report.md) · [JSON](ocdo-data-foundations/result.json) · [metadata](ocdo-data-foundations/meta.json) · [tree](ocdo-data-foundations/source-manifest.json)
- [UK Gov Metadata Exchange Model](ukgov-metadata-exchange-model/report.md) · [JSON](ukgov-metadata-exchange-model/result.json) · [metadata](ukgov-metadata-exchange-model/meta.json) · [tree](ukgov-metadata-exchange-model/source-manifest.json)

Replay verifies reproducibility and artifact consistency, not semantic correctness or owner acceptance. See the [independent checker audit](checker-independent-audit-2026-11-28.md).

## Migration gates

- MoG source admin/push: PASS.
- OCDO and UK MEM push: PASS; admin/maintain false.
- UK MEM branch creation through the integration: **403 blocked**.
- All three target repo lookups and the DAM hub lookup: **404**, existence/access UNVERIFIED.
- No source changes, transfers, recreations, cutover or post-migration validation.


## Candidate checker update — 1 December 2026

Replay #68 above used candidate checker PR46 head a8a5821dca0be75dcb0426780e5872c57814e6f1. Since then, GA-04 execution-path remediation PR #53 was merged at 4bccf9bd45ee6f248f9cc2e7df41a4cdca2cbe9f. The current catalogue main full build #46594392078 passed on a descendant commit, including the expanded 24-test GA-04 suite and C-DIST-01..05. This PR updates the candidate pin to the PR #53 merge commit and triggers a new replay. The prior candidate scores are historical for the earlier checker and are **superseded pending the fresh replay**.


## Ownership and CI checkpoint — 10 December 2026

The public portfolio records five projects moved to gds-dtx on 9 December via [PR #89](https://github.com/cyberdudeuk/cyberdudeuk.github.io/pull/89) and [data/moved.json](../../data/moved.json): DAM capability playbooks, DAM Policy Explorer, DCAT-AP-UK, GitHub Repos Asset Catalogue, and DSIT Advent of Code (dsit-aoc). These are separate from the exact three co-cddo source repositories assessed here; this review did not perform or authorise those moves.

The catalogue now resides at [gds-dtx/github-repos-asset-catalogue](https://github.com/gds-dtx/github-repos-asset-catalogue). PR #46 is merged there. Merge build [#46251038719](https://github.com/gds-dtx/github-repos-asset-catalogue/actions/runs/46251038719) and current-main build [#48077442014](https://github.com/gds-dtx/github-repos-asset-catalogue/actions/runs/48077442014) passed all steps, including C-DIST-01..05; CodeQL [#48372781895](https://github.com/gds-dtx/github-repos-asset-catalogue/actions/runs/48372781895) passed 9 December. PR #67 is merged; current portfolio main Checks [#48386305481](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/48386305481), Docs [#48386305397](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/48386305397), CodeQL [#48386305585](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/48386305585), and Publish [#48386305177](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/48386305177) passed on 9 December.

The latest candidate replay remains the 7 December assessment, not a fresh 10 December source assessment. All three CDDO repositories remain NOT READY. UK MEM Build/Test and Docker are still blocked at missing gen-project and Poetry root package install; CodeQL passes. Source admin rights for OCDO and UK MEM, receiving-side target access, owner decisions, remediation and post-transfer validation remain outstanding.


## Live ownership and replay checkpoint — 12 December 2026

The latest read-only recheck is recorded in [the full 12 December review](replay-review-2026-12-12.md). Key correction to the 10 December snapshot: the original UK MEM repository ID 609158501 now resolves as `gds-dtx/ukgov-metadata-exchange-model`; the old `co-cddo` API route returns HTTP 301. This is an in-place transfer, with exact transfer date/operator not established. The connected identity has pull-only access at the destination. Main remains at the 4 December commit; the old co-cddo Pages URL remains in README and continuity is unverified. Open PR #99 deletes the Docker Image CI workflow without replacement and must not be treated as a fix. Build/Test, Docker and Docs last failed on the recorded `gen-project`/Poetry installation errors; CodeQL passed. The 10 December replay #48586067243 passed for the three November-pinned snapshots, but candidate verdicts remain NOT READY (MoG 6/10, OCDO 5/10, UK MEM 4/10) and it is not a post-transfer assessment.

MoG-Navigator and OCDO Data Foundations remain in `co-cddo` in the observed search results; their GDS-DTX destinations were not found. MoG source admin/maintain/push is available to the connected identity; OCDO source push is available but admin/maintain is not. Transfer and post-transfer validation remain incomplete for both. See the dated review for evidence and exact gates.
