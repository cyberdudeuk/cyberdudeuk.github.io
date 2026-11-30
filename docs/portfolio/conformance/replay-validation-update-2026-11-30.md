# Conformance replay validation update — 30 November 2026

## Catalogue checker remediation is now merged and green

- Catalogue PR [#46](https://github.com/cyberdudeuk/github-repos-asset-catalogue/pull/46) merged on 29 November 2026 at 10:33 UTC. Its final head is `a8a5821dca0be75dcb0426780e5872c57814e6f1`.
- The merged-head full build [#524](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46251043346) passed, including C-DIST-01 through C-DIST-05. The C-DIST-05 evidence is specific: 189 committed check lines were verified unchanged against the published page, including the corrected C-GIT-01 register.
- The latest main-branch full build [#550](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46391430536), on `601cda0388aceccb2a0638c71d939a042e58f415`, completed successfully on 30 November. All focused regression suites, self-tests, lint/repository checks, derived-data checks, published-page checks and C-DIST-01..05 passed. The main-branch Pages, Documentation kit and CodeQL runs on that SHA also passed: [Pages](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46391430490), [Documentation kit](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46391430532), [CodeQL](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46391430492). Dependency review #195 passed on the merged PR head, not asserted for the later main SHA.

## Replay-integrity gap found

The candidate replay pin in `tools/verify_cddo_conformance.py` still pointed to `6381ea0da77a52cdd281e8e17b0e8d70a5faff2d`, which is two commits behind PR #46's final merged head. The intervening commits are `fe1f731f90a83b6943902a944f57460386bcc921` (clarifies distribution-verification scope) and the final merged `a8a5821dca0be75dcb0426780e5872c57814e6f1` (fixes C-SAN-01 and C-DIST-05).

The replay workflow's push trigger was scoped to the old PR #67 branch, which has since been deleted. The main branch's latest `Checks` run [#239](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46357826387) passed 26 checks across 18 projects and the five replay-integrity tests, but did not run the full canonical/candidate replay.

This PR updates the candidate pin to PR #46's final merged head, adds a pin-provenance regression test, and enables the canonical/candidate replay on relevant pull requests to `main`, pushes to `main`, and manual dispatch. CI will re-fetch the three public source repositories at the existing exact snapshots and validate the canonical and candidate outputs independently.

## Source and migration gate (rechecked)

The three source repositories' current main heads still match the pinned assessment snapshots:

- `co-cddo/MoG-Navigator`: `fefdc8e98d2f7e58e95483f505dc1046bec6482e`
- `co-cddo/ocdo-data-foundations`: `39a05f88e554884a9ab6a1975d26114f6e93c3e4`
- `co-cddo/ukgov-metadata-exchange-model`: `3e6c6f5eb6dda6e90ca956d0273f3698fd584212`

Current repository metadata confirms admin access only for MoG-Navigator; the connected identity has push but not admin on OCDO Data Foundations and UK Gov Metadata Exchange Model. Current direct access checks for `gds-dtx/data-asset-management-hub` and the three proposed destination names returned 404, so receiving-side organisation/repository authority is **UNVERIFIED**. This contradicts a prior observation of hub admin access; it is not safe to assume that authority remains available until a successful current check resolves it.

No source repository has been changed, transferred, recreated, or cut over. This work is limited to public code, evidence and CI.

## Replay CI defect found and corrected

The first PR-triggered run, [CDDO conformance replay #60](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46398671420), failed immediately before cloning any source. The canonical output path `cddo-conformance-artifacts/` already exists as tracked evidence, and the verifier correctly refused to overwrite it. The script therefore needs a configurable, isolated output directory for CI, while retaining the refusal to overwrite any existing output. This fix adds `--output-dir`; the workflow writes both canonical and candidate outputs under the runner's temporary directory, then uploads them. A regression test verifies the output directories remain outside the committed evidence tree and checks the PR trigger.


**Status:** PR #74 remains draft. The replay failure is understood; a fresh run after this correction must complete both canonical and candidate replays before the PR can be considered ready.

## Candidate replay results and independent artifact audit

[Workflow run #65](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46399253442) completed successfully in canonical and candidate mode. [Artifact 15369082536](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46399253442/artifacts/15369082536) contains 27 files: 12 canonical files and 15 candidate files (including provenance).

| Repository | Canonical MUST | Candidate MUST | Candidate FAIL | Candidate MANUAL | Candidate SHOULD |
|---|---:|---:|---|---|---:|
| MoG-Navigator | 7/10 | 6/10 | SC-03, SC-04 | SC-05, GA-04 | 1/10 |
| OCDO Data Foundations | 5/10 | 5/10 | SC-01, SC-03, SC-04 | SC-05, GA-02 | 2/10 |
| UK Gov Metadata Exchange Model | 4/10 | 4/10 | SC-04, GA-01, GA-03 | SC-03, SC-05, GA-02 | 3/11 |

Independent artifact validation checked each report's repository/verdict/MUST count and every check-status row against its JSON, each badge JSON message against the verdict/count, each SVG text against the badge, and the candidate source/checker/assessment provenance. All six sets and all three candidate provenance records matched. Candidate results remain review evidence; the existing committed canonical reports are still pinned to the older checker until adoption is approved.

