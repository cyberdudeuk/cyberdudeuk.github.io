# Three-repository GDS-DTX conformance results

**Updated:** 1 December 2026  
**Framework:** 25-check GDS Way/GDS-DTX checker  
**Source scope:** exactly **co-cddo/MoG-Navigator**, **co-cddo/ocdo-data-foundations**, and **co-cddo/ukgov-metadata-exchange-model**.

The 28 November reports remain frozen canonical evidence. The replay now runs both the canonical checker and the remediated candidate checker against the exact pinned source snapshots. Candidate scores are review-only; do not replace canonical results until checker adoption is formally reviewed.

| Repository | Canonical MUST | Candidate MUST | Candidate FAIL | Candidate MANUAL | Candidate SHOULD |
|---|---:|---:|---|---|---:|
| MoG-Navigator | 7/10 | 6/10 | SC-03, SC-04 | SC-05, GA-04 | 1/10 |
| OCDO Data Foundations | 5/10 | 5/10 | SC-01, SC-03, SC-04 | SC-05, GA-02 | 2/10 |
| UK Gov Metadata Exchange Model | 4/10 | 4/10 | SC-04, GA-01, GA-03 | SC-03, SC-05, GA-02 | 3/11 |

**All three candidate assessments remain NOT READY.** The candidate changes several uncertain evidence conditions to MANUAL rather than optimistic PASS/FAIL; it does not make the source repos migration-ready.

## Latest replay and portfolio CI

- Canonical/candidate replay [run #68](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783292): **PASS** for all three pinned source snapshots. Four-output consistency and repository/checker/source provenance validated. [Artifact 15373068721](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783292/artifacts/15373068721) is retained through 30 December; the ZIP was not manually unpacked in this update.
- Portfolio site checks [#46409783259](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783259): **PASS**, 26 checks across 18 projects and 22 browser checks at three widths. Documentation kit [#46409783144](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783144), CodeQL [#46409783253](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783253), and Publish [#46409783294](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783294): **PASS**.
- Catalogue main full build [#46594392078](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392078): **PASS** on 949685f6f1e2be0729b19c2f46f2f01a56d5643d. C-DIST-01 through C-DIST-05 all PASS; C-DIST-05 matched 192 check lines unchanged. C-GIT-01: 516 files, no conflict markers. C-SAN-01: 515 files, 0 findings and 17/17 planted negatives caught.
- Catalogue Documentation kit [#46594392111](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392111), Pages [#46594392118](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392118), and CodeQL [#46594392083](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392083): **PASS**.

See [fresh replay, migration and upstream PR review (1 December)](replay-review-2026-12-01.md) for detailed evidence, blockers and the upstream UK MEM CI failures.

## Frozen canonical reports and evidence

- [MoG-Navigator](mog-navigator/report.md) · [JSON](mog-navigator/result.json) · [metadata](mog-navigator/meta.json) · [source tree](mog-navigator/source-manifest.json)
- [OCDO Data Foundations](ocdo-data-foundations/report.md) · [JSON](ocdo-data-foundations/result.json) · [metadata](ocdo-data-foundations/meta.json) · [source tree](ocdo-data-foundations/source-manifest.json)
- [UK Gov Metadata Exchange Model](ukgov-metadata-exchange-model/report.md) · [JSON](ukgov-metadata-exchange-model/result.json) · [metadata](ukgov-metadata-exchange-model/meta.json) · [source tree](ukgov-metadata-exchange-model/source-manifest.json)

The source manifests are snapshot inventories, not transfer receipts. Replay checks reproducibility and artifact consistency, not semantic correctness or owner acceptance. The separate [independent checker audit](checker-independent-audit-2026-11-28.md) and per-repository remediation remain applicable.

## Migration gates

- MoG-Navigator source admin/push: PASS.
- OCDO and UK MEM source push: PASS; admin/maintain: UNVERIFIED/false.
- UK MEM source branch creation via the connected integration: **403 blocked**.
- All three intended GDS-DTX destination repo lookups and the DAM hub lookup: **404**, existence/rights UNVERIFIED.
- No source repo changes, transfers, recreations, cutover or post-migration validation.
