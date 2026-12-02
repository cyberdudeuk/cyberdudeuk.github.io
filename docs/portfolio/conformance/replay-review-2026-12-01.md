# Conformance replay, migration gates and UK MEM CI review — 1 December 2026

## Replay

[Run #68](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783292) passed canonical and candidate replay for the three pinned public source snapshots on portfolio main commit 5e259a7ad1fd38a96b213b9c900da89444bc886a. Repository identity, four output presence/consistency and provenance checks passed. [Artifact 15373068721](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783292/artifacts/15373068721) is present (29,906 bytes; expires 30 December). The ZIP was not independently unpacked in this update.

| Repository | Source SHA | Canonical MUST | Candidate MUST | Candidate FAIL | Candidate MANUAL | SHOULD |
|---|---|---:|---:|---|---|---:|
| MoG-Navigator | fefdc8e98d2f7e58e95483f505dc1046bec6482e | 7/10 | 6/10 | SC-03, SC-04 | SC-05, GA-04 | 1/10 |
| OCDO Data Foundations | 39a05f88e554884a9ab6a1975d26114f6e93c3e4 | 5/10 | 5/10 | SC-01, SC-03, SC-04 | SC-05, GA-02 | 2/10 |
| UK Gov Metadata Exchange Model | 3e6c6f5eb6dda6e90ca956d0273f3698fd584212 | 4/10 | 4/10 | SC-04, GA-01, GA-03 | SC-03, SC-05, GA-02 | 3/11 |

Canonical evidence remains frozen; candidate not formally adopted. All three NOT READY.

## Catalogue main build

[Run #46594392078](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392078) PASS on 949685f6f1e2be0729b19c2f46f2f01a56d5643d. C-DIST-01..05 PASS; C-DIST-05 verified 192 committed check lines. C-GIT-01: 516 files, no unresolved merge markers. C-SAN-01: 0 findings in 515 files; 17/17 planted negatives detected. Documentation kit [#46594392111](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392111), Pages [#46594392118](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392118), CodeQL [#46594392083](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392083) PASS. The prior C-DIST-05 failure is superseded; no restricted companion was touched.

## Portfolio main checks

On main commit 5e259a7ad1fd38a96b213b9c900da89444bc886a, Checks [#46409783259](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783259) PASS (26 checks/18 projects, 22 browser checks at 3 widths), Documentation kit [#46409783144](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783144), CodeQL [#46409783253](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783253), and Publish [#46409783294](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783294) PASS. Six later automation runs (Digest, Projects board, Triage, Documentation kit, Discover, Scorecard) also completed successfully.

## Source and receiving authority

- MoG-Navigator: admin/maintain/push true — source admin PASS.
- OCDO Data Foundations: push true, admin/maintain false — source admin blocked.
- UK MEM: push true, admin/maintain false — source admin blocked.
- Creating a UK MEM source branch through the integration returned 403, “Resource not accessible by integration”; no source branch/files changed.
- Exact lookups for all three gds-dtx target names and gds-dtx/data-asset-management-hub returned 404. This cannot distinguish missing from inaccessible. Receiving authority is UNVERIFIED. No migration/recreation/cutover.

Public MoG handling concern remains MANUAL for authorised owner/security review only; restricted companion content was not accessed.

## UK MEM upstream PRs

### PR #99 — delete Docker Image CI

[PR #99](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/99) is open and removes the only Docker image build workflow, with no replacement. PR Build/Test [#46071691371](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/46071691371) and CodeQL [#46071691328](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/46071691328) pass; Greetings passes; Docker CI is absent on the PR head. README still documents make docker-serve for the macOS case-sensitivity workaround. Base Docker CI [#44814710105](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/44814710105) fails because Poetry cannot install the project package (no package directory). Base docs deployment [#44814709957](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/44814709957) fails at install for the same reason. **MANUAL / NOT READY:** deleting the workflow hides a defect and removes a documented build gate. The integration denied updating PR #99 body (403), so this review is recorded here.

### Ten open Dependabot PRs

PRs #105, #104, #103, #101, #96, #95, #93, #92, #91, #90 all have Build/Test FAIL, Docker CI FAIL, and CodeQL PASS. Representative test logs say “Command not found: gen-project” after poetry install --no-root; Docker logs say the project package directory is missing during root installation. Main branch Build/Test [#44814710015](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/44814710015) passed with the old lock, so regenerated lock files are implicated.

In sampled Dependabot locks, LinkML is marked with an extra == docs condition while the workflow does not request that extra; pyproject lists docs tooling in main dependencies and repeats several in the docs extra. This is a probable configuration/lock issue, not proven by a clean reproduction. Poetry docs explain that extras are selected with --extras and the extra marker is populated from selected extras: [dependency specification](https://python-poetry.org/docs/dependency-specification/#extra-environment-marker) and [extras](https://python-poetry.org/docs/pyproject/#extras).

Proposed fix (not applied): reconcile main-vs-extra declarations so LinkML CLI is present in test, pin Poetry used for lock generation, use no-root/package-mode for this non-packaged project in Docker/docs installs, retain a Docker smoke build, then clean-install and run make test, make serve and Docker build on an authorised branch. Source branch creation is blocked by 403, so no source remediation is committed or tested.

## Remaining gates

Candidate conformance adoption and source remediation NOT READY; source admin for OCDO/UK MEM MANUAL; destination rights UNVERIFIED; standards owners, consumers, URLs MANUAL; transfer and post-transfer validation NOT STARTED; PR #99 and all ten Dependabot PRs NOT READY.


## Superseding verification — 2 December 2026

The “superseded pending the fresh replay” statement above is now resolved. [Replay #89](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46617848464) completed on 1 December using canonical checker `229057ee48f9c7485b7fae49d01438dce3d7cebb` and candidate checker `4bccf9bd45ee6f248f9cc2e7df41a4cdca2cbe9f`. Both self-tests, exact source identities, four-output presence and cross-artifact consistency passed. Candidate results remain review-only; all three repositories remain NOT READY. See [the consolidated 2 December review](replay-review-2026-12-02.md) for the current table, artifact digest, current main-branch CI and authority gates.
