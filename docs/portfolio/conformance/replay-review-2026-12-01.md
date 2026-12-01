# Conformance replay, migration gates and UK MEM CI review — 1 December 2026

## 1. Latest verified replay

[CDDO conformance replay #68](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783292) completed successfully on portfolio main commit 5e259a7ad1fd38a96b213b9c900da89444bc886a. Canonical and candidate modes both ran against the exact pinned public source commits and passed repository identity, output presence, consistency and provenance validations. Artifact [15373068721](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783292/artifacts/15373068721) is present (29,906 bytes, expiry 30 December 2026). The automation reviewed the job logs and artifact metadata but did not download/unpack the ZIP independently this run.

| Source repository | Pinned main SHA | Canonical MUST | Candidate MUST | Candidate failures | Candidate MANUAL | SHOULD |
|---|---|---:|---:|---|---|---:|
| MoG-Navigator | fefdc8e98d2f7e58e95483f505dc1046bec6482e | 7/10 | 6/10 | SC-03, SC-04 | SC-05, GA-04 | 1/10 |
| OCDO Data Foundations | 39a05f88e554884a9ab6a1975d26114f6e93c3e4 | 5/10 | 5/10 | SC-01, SC-03, SC-04 | SC-05, GA-02 | 2/10 |
| UK Gov Metadata Exchange Model | 3e6c6f5eb6dda6e90ca956d0273f3698fd584212 | 4/10 | 4/10 | SC-04, GA-01, GA-03 | SC-03, SC-05, GA-02 | 3/11 |

The canonical evidence remains frozen at the 28 November baseline. The candidate is not formally adopted. All three are NOT READY; the candidate results are not a transfer decision or source-owner approval.

## 2. Latest catalogue build — C-DIST-05 is resolved

Full main-branch build [#46594392078](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392078) completed successfully on commit 949685f6f1e2be0729b19c2f46f2f01a56d5643d.

- C-DIST-01 to C-DIST-05: **PASS**. C-DIST-05 verified 192 committed check lines unchanged against the published page.
- C-GIT-01: **PASS**, 516 files read, no unresolved merge markers.
- C-SAN-01: **PASS**, 0 findings across 515 files; all 17 planted negative examples were caught.
- [Documentation kit #46594392111](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392111), [Pages #46594392118](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392118), and [CodeQL #46594392083](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46594392083): **PASS**.

The prior C-DIST-05 failure is historical and superseded by this fresh main run. No private OFFICIAL-SENSITIVE companion contents/build were inspected, copied, executed, exposed or altered.

## 3. Portfolio site latest checks

Current portfolio main commit 5e259a7ad1fd38a96b213b9c900da89444bc886a:

- [Checks #46409783259](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783259): **PASS** — 26 checks across 18 projects; 22 browser checks at 3 widths.
- [Documentation kit #46409783144](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783144): **PASS**.
- [CodeQL #46409783253](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783253): **PASS** (JavaScript and Python).
- [Publish #46409783294](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46409783294): **PASS**.
- Six later automation runs on the same commit (Digest, Projects board, Triage, Documentation kit, Discover, Scorecard) all completed successfully.

## 4. Source and destination permission recheck

| Repository | Current permissions for connected identity | Migration gate |
|---|---|---|
| co-cddo/MoG-Navigator | Admin, maintain, push: true | Source authority PASS |
| co-cddo/ocdo-data-foundations | Push: true; admin/maintain: false | Source admin blocked |
| co-cddo/ukgov-metadata-exchange-model | Push: true; admin/maintain: false | Source admin blocked |

Attempting to create a UK MEM source branch via the connected integration returned HTTP 403 (“Resource not accessible by integration”). The earlier source-side 403 is confirmed again; no source files or branches were changed.

Direct API lookup for all three intended destination names (gds-dtx/MoG-Navigator, gds-dtx/ocdo-data-foundations, gds-dtx/ukgov-metadata-exchange-model) and gds-dtx/data-asset-management-hub returned 404. These responses do not distinguish inaccessible from nonexistent. Destination membership, transfer rights, repo creation rights, target owner, and target policy are therefore **UNVERIFIED**. No transfer/recreation/cutover was attempted.

The public MoG-Navigator handling-marking concern remains **MANUAL** for an authorised security/owner review. No restricted companion content was accessed or exposed.

## 5. UK Gov Metadata Exchange Model upstream PR due diligence

### PR #99 — remove Docker Image CI

[PR #99](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/99) remains open. It deletes the only workflow that builds the Docker image; the PR head has no replacement Docker build.

PR checks: [Build/Test #46071691371](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/46071691371) and [CodeQL #46071691328](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/46071691328) PASS; Greetings PASS. The Docker check is absent because the workflow is deleted. The README still documents make docker-serve as the workaround for macOS case-sensitivity limitations in model generation.

Base main's [Docker Image CI #44814710105](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/44814710105) FAILS at poetry install: Poetry attempts to install the project package, but no package directory exists. The main branch's [documentation deploy #44814709957](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/44814709957) also FAILS at dependency installation for the same root-package issue. Deleting the Docker CI workflow masks this existing failure and removes validation of a documented Docker path. **Recommendation: MANUAL / do not merge** until the Docker install/build is repaired and a replacement smoke test passes.

The connected integration returned 403 when updating the PR description, so this review note is recorded here rather than on PR #99.

### Ten open Dependabot PRs — all blocked

PRs #105, #104, #103, #101, #96, #95, #93, #92, #91 and #90 all remain open. Every one has Build/Test **FAIL**, Docker Image CI **FAIL**, and CodeQL **PASS**. Representative test logs fail at make test with Command not found: gen-project after poetry install --no-root; representative Docker logs fail because the current project package cannot be installed (no package directory). This is not green dependency maintenance and none is merge-ready.

The main branch Build/Test run [#44814710015](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/44814710015) passed on the pre-update lock, which makes the lock regeneration a strong suspect for the gen-project regression. In sampled Dependabot lock files, LinkML is still in the main group but has an extra == docs marker; the workflow does not request the docs extra. pyproject.toml declares the same docs tooling in main dependencies and repeats several in the docs extra. This is a **probable lock/extra configuration cause, not yet proven by an isolated reproduction**. Poetry documentation says extras are selected explicitly with --extras and the extra marker reflects selected extras: [dependency specification](https://python-poetry.org/docs/dependency-specification/#extra-environment-marker), [extras](https://python-poetry.org/docs/pyproject/#extras).

### Proposed remediation (not applied)

1. Resolve the dependency declaration/lock-generation ambiguity so LinkML CLI is present in the main test environment; either remove redundant extras for dependencies that are always required or consistently request the required extra in test/docs commands. Pin the Poetry version used to regenerate and consume the lock file.
2. Correct Docker and docs installation so a docs/model repository with no installable package root uses an explicit no-root/package-mode approach and includes its required tooling. Keep the Docker image CI rather than deleting the only Docker build check.
3. In an authorised source branch, run a clean lock regeneration with a pinned Poetry version, then make clean, poetry install, make test, make serve, and a Docker image build. Inspect generated schemas/docs and the resulting lock diff. Re-run all PR checks before considering acceptance.

Source branch creation is blocked by integration HTTP 403, so no source-side remediation was committed or tested.

## 6. Remaining gates

- Candidate conformance improvements and source remediation: NOT READY / source-side work blocked.
- Source admin rights for OCDO and UK MEM: MANUAL.
- Destination rights and target repository existence: UNVERIFIED.
- Standards owner decisions, consumers and URLs: MANUAL.
- Transfer execution and post-transfer validation: NOT STARTED.
- PR #99 and the ten Dependabot PRs: NOT READY based on CI evidence.
