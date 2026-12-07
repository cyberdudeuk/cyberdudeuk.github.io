# Portfolio completion review — 7 December 2026

**Scope:** public-safe due diligence, conformance remediation and preparation for transfer of exactly `co-cddo/MoG-Navigator`, `co-cddo/ocdo-data-foundations`, and `co-cddo/ukgov-metadata-exchange-model` into `gds-dtx`. No transfer or recreation is performed by this review.

## Central remediation PRs and current CI

- [Catalogue PR #46](https://github.com/cyberdudeuk/github-repos-asset-catalogue/pull/46): closed/merged. Current main push head `4cced4c8cfe74c2fad2fc58fb16a8252680a1241`. Build [#47662441659](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/47662441659), Documentation kit [#47662441657](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/47662441657), and CodeQL [#47662441784](https://github.com/cyberdudeuk/github-repos-asset-catalogue/actions/runs/47662441784) all completed successfully on 6 December.
- Build job inspected: all 47 steps passed, including independent SC/GA suites, checker self-test, scoring, dependency/security checks, derived-data reproducibility, C-DIST-01 through C-DIST-05 and C-SAN-01. **No failed steps in this run.**
- C-DIST-05 historical public mismatch remains resolved by successful published-page distribution verification. The restricted OFFICIAL-SENSITIVE companion has not been accessed, copied, executed, exposed or altered.
- [Portfolio PR #67](https://github.com/cyberdudeuk/cyberdudeuk.github.io/pull/67): closed/merged. Current main push head `24f971d67c7f51da00d7f9afaad91ee7271b738e`. Checks [#47767841086](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/47767841086), Documentation kit [#47767841002](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/47767841002), CodeQL [#47767840995](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/47767840995), and Publish [#47767840994](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/47767840994) all completed successfully on 7 December. Checks job steps inspected: site, unit, JS syntax, lint, browser and vaccination checks all passed.
- PR #78 (migration evidence refresh) is merged. PR #80 (licence discovery correction) is merged and validated. These are historical merged changes, not open requests.

## Current candidate conformance status

Latest full candidate replay remains 1 December; no fresh source remediation replay is claimed here. Frozen canonical evidence and candidate review results remain distinct.

| Source | Candidate MUST | Candidate FAIL | Candidate MANUAL | Verdict |
|---|---:|---|---|---|
| MoG-Navigator | 6/10 | SC-03, SC-04 | SC-05, GA-04 | NOT READY |
| OCDO Data Foundations | 5/10 | SC-01, SC-03, SC-04 | SC-05, GA-02 | NOT READY |
| UK Gov Metadata Exchange Model | 4/10 | SC-04, GA-01, GA-03 | SC-03, SC-05, GA-02 | NOT READY |

Replay PASS means reproducibility, source/checker identity and cross-artifact consistency passed; it does not imply migration readiness. Candidate evidence is review-only and not adopted as canonical.

## UK MEM — latest main CI failures and exact log evidence

Current main commit is `4437a27b27fe0fb20bb51493d45b4c4858d2f32b`, merged from Dependabot PR #105 (setuptools 84.1.0). The latest workflow runs found on this main commit are from 4 December:

- Build/Test [#47373464609](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/47373464609): **FAIL**, job step `Run test suite`. Dependencies install; `make test` invokes `poetry run gen-project -d project src/model/uk_cross_government_metadata_exchange_model.yaml`; Poetry reports `Command not found: gen-project`, Make exits 2.
- Docker [#47373464625](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/47373464625): **FAIL**, step `Build the Docker image`. `make install` attempts to install root project `uk-cross-government-metadata-exchange-model (0.1.0)`, but no package directory is found. Poetry explicitly recommends `--no-root` for dependency-only installs. Docker exits 1.
- Docs [#47373465116](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/47373465116): **FAIL**, step `Install dependencies`, same root-package installation error; build docs skipped.
- CodeQL [#47373464684](https://github.com/co-cddo/ukgov-metadata-exchange-model/actions/runs/47373464684): **PASS**.

These logs confirm the concrete failures; they do not prove a successful fix. Suggested reversible upstream remediation (not applied): clarify dependency groups so `gen-project` is installed for tests; use Poetry dependency-only `--no-root` consistently where packaging is not intended; regenerate lock with pinned Poetry; add clean environment checks for CLI availability, docs build and Docker smoke. Do not remove the Docker workflow as a workaround.

The last source branch creation attempt through the integration returned HTTP 403. No source files or workflow were modified.

## Source/receiving rights and migration gates

- MoG-Navigator source admin/maintain/push: **PASS**.
- OCDO Data Foundations and UK MEM source push: **PASS**; admin/maintain rights unavailable to this connection: **MANUAL / UNVERIFIED**.
- GDS-DTX target API lookups for all three exact destination names: **404**. This cannot distinguish missing from restricted; destination existence, visibility, membership and create/transfer authority: **UNVERIFIED**.
- Standards, licence, security-reporting, third-party impact, consumer contract and owner decisions: **MANUAL**.
- Public MoG handling-marking concern: **MANUAL**, authorised owner/security disposition required. Restricted companion material not accessed.
- Transfer/recreation, cutover and post-migration validation: **NOT STARTED**.

## Actions required

1. Source/org admins provide admin-level transfer authority for OCDO and UK MEM, or an approved admin-led transfer route.
2. GDS-DTX admin verifies destination existence/access and effective receiving authority for the three exact repo names.
3. UK MEM maintainers authorize a branch/PR to fix the dependency installation, CLI and Docker/docs build failures, then rerun clean CI.
4. Standards/licence/security owners resolve MANUAL evidence and governance decisions.
5. Authorized security/handling owner dispositions the public MoG marking concern.
6. Reassess all three exact pinned sources after approved remediation; only then plan transfer safeguards and post-migration validation.

**Disposition:** central remediation CI PASS; UK MEM current main Build/Test, Docker and Docs FAIL; CodeQL PASS; all three candidates NOT READY; destination authority UNVERIFIED; migration execution and post-migration validation NOT STARTED.
