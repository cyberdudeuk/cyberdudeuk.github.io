# Independent audit of the GDS-DTX conformance checker

**Date:** 28 November 2026  
**Audited revision:** `cyberdudeuk/github-repos-asset-catalogue/tools/conformance.py@229057ee48f9c7485b7fae49d01438dce3d7cebb`  
**Scope:** Code-level correctness and evidential limits of the 25-check checker, separate from its reproducibility.

## Conclusion

The replay demonstrates reproducibility of the checker output for the three pinned repositories. It does not establish that each check faithfully interprets the source standard, that every relevant case is covered, or that a PASS is sufficient evidence. The existing repository-level assessments remain **provisional pending this independent audit**.

## Findings

| ID | Severity | Finding | Remediation / validation |
|---|---|---|---|
| AUD-01 | High | SC-05 collapses conditional third-party impact into a changelog + SemVer + Issues-enabled heuristic. It does not check release notes, known-issues linkage or their substantive content; an enabled issue tracker is not proof of a public known-issues list. | Split into explicit evidence checks; verify third-party impact; check real release notes and known-issues link/content; unit tests for absent, malformed, stale and unrelated artifacts. |
| AUD-02 | High | GA-02 requires top-level workflow permissions and can fail valid job-level scoped permissions. It also doesn't prove effective permissions across jobs, reusable workflows or token scope. | Parse YAML; evaluate workflow-level and job-level permissions, inheritance, reusable workflows and effective minimum permissions. Add fixtures for workflow-only, job-only, mixed, omitted and write-all. |
| AUD-03 | High | GA-03 trigger parser is handwritten and has YAML syntax edge cases; its blanket risky-trigger rule does not model trust context or mitigation. | Use YAML parser with explicit YAML 1.2/1.1 handling; enumerate trigger forms and trust/permission context. Distinguish risky trigger requiring review from demonstrated vulnerability. Test flow, mapping, quoted keys, YAML boolean `on`, anchors, malformed YAML and nested forms. |
| AUD-04 | High | GA-04 and GA-05/06 are pattern checks, not full security analysis. GA-04 only inspects detected `run:` text; indirect scripts/composite actions and expression contexts may evade it. GA-05/06 rely on secret-reference naming. | Keep results labelled static heuristic, never security certification. Expand analysis to local scripts, composite actions and referenced reusable workflows; identify literal secrets without exposing them; test both evasion and benign false positives. |
| AUD-05 | Medium | SC-03 path discovery is bounded to root/docs patterns; licence text matching is a substring heuristic and may mistake an unrelated or incomplete file for compliant licence evidence. | Identify licence files case-insensitively across supported paths; inspect canonical SPDX/recognised text and separate code/documentation licensing scope. Test multiple licence files, nested paths, partial text and conflicting licence declarations. |
| AUD-06 | Medium | SC-04 and VD-01 check presence/string patterns, not live usability, correctness, privacy or reachability. Email regex is syntactic; disclosure URLs can be stale or contextually wrong. | Label route checks as syntactic. Validate URL host/path exactly and safely without submitting data; record reachability and route semantics separately. Do not publish or expose private contacts during checks. |
| AUD-07 | Medium | GA-07 regex for CODEOWNERS can treat simple pattern matches as coverage without GitHub's actual pattern precedence/last-match behaviour. | Implement or validate actual CODEOWNERS semantics; fixtures for root/nested patterns, negation/precedence and team/user owners; compare with GitHub behaviour. |
| AUD-08 | Medium | TD-01–03 treat filename/string presence as dependency policy proof. They may not establish package/ecosystem coverage, correct cooldown syntax, or configured PR limit semantics for each update group. | Parse configuration and validate all applicable ecosystem/package groups; test missing, invalid, contradictory and correctly configured cases. |
| AUD-09 | Medium | SC-01 is a README word-count proxy, not a README quality/user-needs check; SC-02 recent-history sample and heuristic may misrepresent overall history. | Keep objective checks separate from quality review. Report sample size and sampling method, and include MANUAL review criteria for content quality. |
| AUD-10 | Medium | MS-01 checks a single file name/presence; it cannot validate completeness or correct classification/handling instructions. | Treat presence as a gate only; inspect completeness and consistency with repository classification in restricted review. Never copy sensitive content into public evidence. |
| AUD-11 | Low | Assessment denominators exclude N/A and MANUAL from totals, but presentation should make applicability and unassessed checks transparent; a score alone can imply a broader assessment than performed. | Publish separate counts for applicable, PASS, FAIL, EXCEPTION, MANUAL and N/A; show evidence completeness and scope in badge/report. |
| AUD-12 | High | Checker replay comparisons only compare `checks` and `verdict`, not every generated artifact byte-for-byte. Badge/report/meta/tree-manifest consistency is not independently asserted. | Compare all canonical generated artifacts and their digests; verify report tables, badge JSON/SVG, metadata, manifest and result JSON internally agree. |

## Required next steps

1. Preserve the canonical replay as **reproducibility evidence**, not semantic validation.
2. Fix the checker defects at source, with focused tests and independently reviewed criteria, before recalculating the three repository verdicts.
3. Re-run the audit against the repaired checker and pinned snapshots; verify every corrected case and test false-positive/false-negative fixtures.
4. Refresh all report/badge/JSON outputs and compare every generated artifact, not only result checks/verdict.
5. Reconcile the latest PR head and replay revision; report any mismatch as UNVERIFIED.

No source CDDO repository has been modified by this audit.

## Follow-up code inspection (same pinned revision)

A full-file read refined the initial findings:

- **SC-05 confirmed:** for public repositories with unknown third-party impact, it tests changelog file presence, any SemVer-like token anywhere in the file, and `meta.has_issues` defaulting to `true`. That is not evidence that release notes, known issues, and semantic versioning are all substantively met. Missing metadata silently defaults to optimistic `true`. Owner-confirmed `third_party_impact: false` makes the check N/A. Proposed correction: require explicit third-party-impact evidence and a human evidence review of changelog/release/known-issues content, or mark MANUAL until implemented; never default missing known-issues metadata to true.
- **GA-02 confirmed, with nuance:** it tests for a workflow-level `permissions:` declaration, and separately catches `permissions: write-all`. Job-level least-privilege declarations can be legitimate, but the current checker may fail them as missing workflow-level permissions. Also it is regex-based and does not calculate effective permissions or inherited/reusable-workflow context. Proposed correction: parse YAML and evaluate effective workflow/job permission scopes. A workflow-wide restrictive block may still be a sensible default; assess policy separately from validity.
- **GA-03 confirmed, but not entirely untested:** existing self-test includes mapping-form `pull_request_target` and flow-style `workflow_run`. However trigger parsing remains regex and fixtures do not cover all YAML forms, quoting, anchors, malformed files or nested edge cases. This is a coverage gap, not a claim that the current known forms all fail.
- **GA-04 confirmed:** run extraction and injection regex are line-based and not a complete shell/GitHub-expression AST. The tests cover env-safe interpolation and direct issue-body interpolation in a multiline run, not scripts, composite/reusable actions or all expression forms.
- **GA-05/06 confirmed:** secret names are heuristics; they cannot reliably identify arbitrary PATs or prove that AWS credentials are exclusively OIDC.
- **Replay integrity confirmed:** the replay workflow compared `checks` and `verdict` in JSON, not every report/badge/metadata artifact. Full-file self-test is a synthetic suite using the same evaluator; it is not independent expected-result validation for every rule.

This appendix supersedes broad wording in the earlier audit where it implied a specific parser defect without distinguishing tested forms from untested edge cases. The verdicts stay provisional pending correction and test evidence.
