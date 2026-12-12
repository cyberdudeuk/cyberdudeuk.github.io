# Portfolio and CDDO migration status review — 12 December 2026

**Scope:** exactly `co-cddo/MoG-Navigator`, `co-cddo/ocdo-data-foundations`, and `co-cddo/ukgov-metadata-exchange-model`. This review records externally observed repository state and does not perform or authorise transfer, recreation, settings changes or cutover.


## Live GitHub recheck — 12 December 2026

This section supersedes the 10 December ownership checkpoint below where it conflicts with the live repository owner and permission results. It records the state visible to the connected GitHub identity; a 404/redirect or connector permission result is not treated as proof of absence.

### UK MEM destination now exists

- Repository search resolves the original repository ID **609158501** as `gds-dtx/ukgov-metadata-exchange-model`, public, default branch `main`. The old `co-cddo/ukgov-metadata-exchange-model` API endpoint returns HTTP 301 to the new owner. This confirms that the repository has been transferred/renamed in place rather than recreated; the exact transfer date and transfer operator are not established by this check.
- The connected identity `cyberdudeuk` currently has **pull/read only** on the GDS-DTX repository (`admin=false`, `maintain=false`, `push=false`). Destination write/admin authority is therefore not available through this connection at this checkpoint.
- Destination main remains at `4437a27b27fe0fb20bb51493d45b4c4858d2f32b`, the same source snapshot previously recorded on 4 December. README still points to `https://co-cddo.github.io/ukgov-metadata-exchange-model/`; Pages URL, deployment, DNS/redirect and consumer continuity after the owner change remain **UNVERIFIED**.
- Existing open PR #99 is still open in the new GDS-DTX repository: [Delete .github/workflows/docker-image.yml](https://github.com/gds-dtx/ukgov-metadata-exchange-model/pull/99). Its exact diff deletes the entire 18-line Docker Image CI workflow and adds no replacement. It is not a remediation of the failing Docker build; do not merge it as a way to turn CI green.
- The 4 December main-branch runs remain the latest observed baseline: [Build/Test #47373464609](https://github.com/gds-dtx/ukgov-metadata-exchange-model/actions/runs/47373464609) FAIL (`gen-project` command not found); [Docker #47373464625](https://github.com/gds-dtx/ukgov-metadata-exchange-model/actions/runs/47373464625) FAIL (Poetry attempts to install a root project package that is not present); [Docs #47373465116](https://github.com/gds-dtx/ukgov-metadata-exchange-model/actions/runs/47373465116) FAIL (same root-package install); [CodeQL #47373464684](https://github.com/gds-dtx/ukgov-metadata-exchange-model/actions/runs/47373464684) PASS. No fix or fresh CI run is claimed.
- The destination PR list now includes open dependency-update PRs #90–#96, #101, #103, #104 and #106 in addition to #99; each needs normal compatibility/security review rather than blanket merging. PR #105 is merged. This inventory is a point-in-time search result, not an exhaustive assessment of each PR's checks.

### Other two in-scope repositories

- `co-cddo/MoG-Navigator` remains in the source organisation and the connected identity has admin/maintain/push. No matching `gds-dtx/MoG-Navigator` destination was returned by repository search. Transfer not verified.
- `co-cddo/ocdo-data-foundations` remains in the source organisation; connected identity has push but not admin/maintain. No matching `gds-dtx/ocdo-data-foundations` destination was returned. Transfer not verified.
- The three-repository scope is unchanged. UK MEM's in-place move is an observed external state change; it does not mean the other two have moved or that post-transfer validation is complete.

### Current disposition

| Repository | Observed location | Connected identity rights | Migration/validation status |
|---|---|---|---|
| MoG-Navigator | `co-cddo` | Source admin/maintain/push | Not transferred; destination not verified |
| OCDO Data Foundations | `co-cddo` | Source push only | Not transferred; source admin and destination not verified |
| UK Gov Metadata Exchange Model | `gds-dtx` (same repository ID) | Destination pull only | Transfer observed; post-transfer CI, Pages, consumer, settings and ownership validation incomplete |

The 10 December portfolio-head workflow [replay #48586067243](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/48586067243) completed successfully. Its artifact [16423894260](https://github.com/cyberdudeuk/cyberdudeuk.github.io/actions/runs/48586067243/artifacts/16423894260) was downloaded and inspected. It contains canonical and candidate outputs for all three **November-pinned source snapshots**; the candidate checker is pinned to `4bccf9bd45ee6f248f9cc2e7df41a4cdca2cbe9f`. Candidate verdicts remain NOT READY: MoG 6/10 MUST, OCDO 5/10, UK MEM 4/10. Candidate MANUAL results are not passes. This is a successful reproducibility run, not a fresh assessment of the moved UK MEM repository or current source heads.

No repository was moved, recreated, renamed, made public/private, or modified by this review. No PR was merged and no workflow or deployment was changed. Next safe work is a fresh read-only post-transfer audit of the GDS-DTX UK MEM instance, a fresh source snapshot/conformance replay where source read access permits, and preparation of approved fixes; write operations remain blocked by the current connected identity's permissions.
