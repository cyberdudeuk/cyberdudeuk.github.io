# Conformance replay and migration review — 2 December 2026

## Executive status

The latest completed conformance replay is [run #89](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46617848464), completed 1 December 2026. It successfully executed the canonical and candidate checkers against the exact three public source snapshots. The replay process passed; **all three candidate repository verdicts remain NOT READY**.

The replay job log confirms:
- canonical checker `229057ee48f9c7485b7fae49d01438dce3d7cebb`;
- candidate checker `4bccf9bd45ee6f248f9cc2e7df41a4cdca2cbe9f`;
- both checker self-tests passed, each with 11 deliberate breaks plus the missing-evidence rule;
- repository identity, four-output presence and cross-artifact consistency passed for each repository;
- the committed evidence tree was not modified.

[Artifact 15471786047](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46617848464/artifacts/15471786047) contains 27 files (29,871 bytes), SHA-256 `76a191474955e1796699747e1e28a050ee8a29fcc5550b9aa410562b92ca37f9`, expires 31 December 2026.

## Candidate results

| Repository | Exact source SHA | Canonical MUST | Candidate MUST | Candidate FAIL | Candidate MANUAL | Candidate SHOULD | Verdict |
|---|---|---:|---:|---|---|---:|---|
| MoG-Navigator | `fefdc8e98d2f7e58e95483f505dc1046bec6482e` | 7/10 | 6/10 | SC-03, SC-04 | SC-05, GA-04 | 1/10 | **NOT READY** |
| OCDO Data Foundations | `39a05f88e554884a9ab6a1975d26114f6e93c3e4` | 5/10 | 5/10 | SC-01, SC-03, SC-04 | SC-05, GA-02 | 2/10 | **NOT READY** |
| UK Gov Metadata Exchange Model | `3e6c6f5eb6dda6e90ca956d0273f3698fd584212` | 4/10 | 4/10 | SC-04, GA-01, GA-03 | SC-03, SC-05, GA-02 | 3/11 | **NOT READY** |

Canonical reports remain frozen. Candidate results are review-only and must not replace canonical evidence until the checker adoption decision and output review are recorded. MANUAL is unresolved evidence, not a pass.

## Current main-branch CI

### Repository conformance catalogue

Catalogue main is `1e82792f6aebcce4694ca832139d4f06c8ca046e`.

- [Full build #633](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46761235996): **PASS**; all 47 build steps succeeded.
- [Documentation kit #232](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46761235872): **PASS**.
- [CodeQL #323](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/46761235884): **PASS**.
- C-DIST-01 through C-DIST-05: **PASS**. C-DIST-05 matched 192 committed check lines unchanged.
- C-GIT-01: **PASS**, 516 tracked files checked and no unresolved merge markers.
- C-SAN-01: **PASS**, zero findings in 515 files; all 17 planted negative examples detected.

This supersedes the historical C-DIST-05 failure. No private companion or OFFICIAL-SENSITIVE content/build was inspected, copied, executed, exposed or changed.

### Portfolio site and replay framework

Portfolio main is `6b70339cb51f87144fb1d035111f904282d266bb`.

- [Checks #270](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46810340553): **PASS**, including unit tests, linting, browser checks and browser check vaccinations.
- [Documentation kit #192](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46810340676): **PASS**.
- [CodeQL #273](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46810340573): **PASS**.
- [Publish #69](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46810340549): **PASS**.
- [Projects board #33](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46813746013) and [Triage #17](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/46811699801): **PASS**.

PR #46 and PR #67 were merged on 29 November. This review records subsequent main-branch verification; it does not initiate further merges.

## Source repository and upstream PR review

### Source permissions and exact snapshots

| Repository | Current main SHA | Admin | Maintain | Push | Assessment |
|---|---|---:|---:|---:|---|
| [MoG-Navigator](https://github.com/co-cddo/MoG-Navigator) | `fefdc8e98d2f7e58e95483f505dc1046bec6482e` | true | true | true | Source admin **PASS** |
| [OCDO Data Foundations](https://github.com/co-cddo/ocdo-data-foundations) | `39a05f88e554884a9ab6a1975d26114f6e93c3e4` | false | false | true | Push **PASS**; source admin **UNVERIFIED / unavailable** |
| [UK Gov Metadata Exchange Model](https://github.com/co-cddo/ukgov-metadata-exchange-model) | `3e6c6f5eb6dda6e90ca956d0273f3698fd584212` | false | false | true | Push **PASS**; source admin **UNVERIFIED / unavailable** |

The previous attempt to create a UK MEM source branch through the connected integration returned HTTP 403. No branch or file was changed. No fresh branch-creation attempt was made.

### UK MEM open pull requests

The current inventory has 11 open PRs:
- [#99 — delete Docker Image CI](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/99)
- Dependabot: [#105](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/105), [#104](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/104), [#103](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/103), [#101](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/101), [#96](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/96), [#95](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/95), [#93](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/93), [#92](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/92), [#91](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/91), [#90](https://github.com/co-cddo/ukgov-metadata-exchange-model/pull/90).

All ten Dependabot PRs remain open and unmerged. The previously collected evidence reports Build/Test and Docker CI failures on all ten, with CodeQL passing. In this checkpoint, the latest retrieved check runs for #93 and #96 still show Build/Test and Docker failures; CodeQL passed for #93. The other eight were not re-run during this checkpoint, so their status is carried forward from the 1 December review rather than presented as fresh CI.

### PR #99 — Docker workflow deletion

The current diff deletes only `.github/workflows/docker-image.yml`. PR Build/Test [#46071691371](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/46071691371) and CodeQL [#46071691328](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/46071691328) passed. The Docker check is absent on the PR head because the workflow is removed. The base Docker and docs installation failures were previously traced to Poetry attempting to install a root package although the repository has no package directory. Deleting the workflow hides that failure and removes a documented build gate rather than repairing it.

**Status: MANUAL / NOT READY.** No PR merge, source update or CI workflow change was made.

### Issue #100 — strict YAML 1.2 compatibility

[Issue #100](https://github.com/co-cddo/ukgov-metadata-exchange-model/issues/100) remains open. Its `endpointURL` description contains a multiline quoted scalar with an unindented continuation line. The suggested block-scalar form is a reasonable proposed correction, but no source change or strict-parser validation has been completed. The source maintainer should make the correction on an authorised branch and add strict YAML 1.2 parsing to CI if accepted.

## Receiving-side authority

Direct API lookups on 2 December for:
- `gds-dtx/MoG-Navigator`
- `gds-dtx/ocdo-data-foundations`
- `gds-dtx/ukgov-metadata-exchange-model`
- `gds-dtx/data-asset-management-hub`

all returned HTTP 404. A 404 does not distinguish a missing repository from restricted visibility. Destination existence, organisation membership and effective receiving authority therefore remain **UNVERIFIED**. No destination repository was created or modified.

## Handling boundary

A public MoG-Navigator document carries a handling marking and references non-public companion artefacts. This requires authorised owner/security review through the appropriate restricted channel. No restricted companion content or build was accessed, copied, executed, exposed or changed. Do not reproduce restricted references in public remediation records.

## Actions required before migration

1. Obtain source-admin authority or a source-admin-led transfer route for OCDO Data Foundations and UK MEM.
2. Confirm the user's effective GDS-DTX organisation and repository permissions, and the exact receiving repository names/visibility.
3. Obtain the authorised owner/security disposition for the public MoG handling-marking concern.
4. Resolve the candidate FAIL and MANUAL evidence for each repository, then record a checker-adoption decision before changing canonical conformance reports.
5. For UK MEM, have an authorised maintainer repair and validate the root package/install workflow, retain a real Docker smoke build if Docker remains documented, review the ten Dependabot PRs, and resolve or formally disposition issue #100.
6. Confirm standards stewardship, consumer dependencies, canonical URLs/Pages, licences, branch protections, Actions policy, secrets/environment recreation and rollback ownership.
7. Only after all gates pass, schedule a separately authorised native transfer; then validate refs/history/issues/PRs, access/settings, CI, Pages and every known consumer.

**Migration disposition:** not started. No transfer, recreation, rename, visibility change, cutover, release, deployment or post-migration validation was attempted.