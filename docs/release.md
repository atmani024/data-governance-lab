# Release desk

## v0.2.0 development preview

Seven assignments cover traceability, reporting, adoption, investment, migration, ethical reuse and a fictional scope decision. New features include translated prompts, workshop and interview formats, a source directory, explicit decision effects, a case schema, a local replay helper, a pilot log and a package icon. The standalone chat edition and plugin share the same source files. Current limitations include possible model drift, player-readable case data and no durable account state.

| Work | Status | Exit evidence |
|---|---|---|
| M0–M1 | Drafted | [Product scope](product-specification.md), [design review](review.md) |
| M2–M3 | Implemented, calibration pending | Confirm fact preservation and cite player turns for each row in two real transcripts |
| M4–M5 | Implemented, live validation pending | Compare repeated draws and exercise both live retrieval and missing-source behavior |
| M6–M7 | Seven assignments, runtime testing pending | Independently complete each title, then retest on mobile and across languages |
| M8 | Local checks pass | [Behavior probes](../tests/PLAYTEST.md), [pilot protocol](../tests/pilot.md), [blank log](../tests/pilot.csv) |
| M9 | Art and listing drafted | Review icon on small screens and verify publisher attribution |
| M10 | Publisher action pending | Confirm publishing identity, support and [privacy draft](privacy-draft.md) |
| M11 | Unsubmitted | Resolve scans, review feedback and obtain separate launch approval |
| M12 | Planned | Triage feedback, verify official sources and repeat regressions on each revision |

## Local evidence and limits

The release tests exercise seven case files, 20 named branches plus seven defaults and three extra allocations, 81 score combinations and all feasible dispatch inspection subsets. The 30 scripted sequences are deterministic tests with placeholder answers. They do not measure conversational performance, player satisfaction or fairness. The replay helper validates permitted moves and immediate effects. It does not interpret prose or adjudicate a real assessment. No simulator session data is uploaded by these tools.

## Before submitting

1. Confirm the right organization, project, submission permissions and individual or business verification at [OpenAI Plugins](https://platform.openai.com/plugins). Confirm the public name. The package uses the repository handle until verified.
2. Approve an accessible support channel and public privacy policy. Check the linked identity, actual data flows and retention practice. Provide the URLs in listing metadata or required portal fields. Do not treat successful ZIP validation as policy approval.
3. Complete independent testing on supported clients. Keep approved examples anonymous. Confirm classroom suitability, originality and rights to materials. Recheck [guidelines](https://developers.openai.com/plugins/plugin-guidelines) and [package constraints](https://developers.openai.com/plugins/deploy/submission-errors) at release.
4. Resolve blockers, review the branch, update branch-specific download references when merging, pick a fresh semantic version, build from the approved commit and record its hash. Compare a clean install to the reviewed files. No API credentials, private records or local execution hooks belong in the ZIP.
5. With permission, upload only the built plugin ZIP to the verified identity. Inspect Metadata & Skills findings, fix source files and rebuild. Wait for successful scans. Confirm regions, localized descriptions, support and applicable attestations. Review the [submission steps](https://developers.openai.com/plugins/deploy/submission). Submit only the selected final draft.
6. Track review feedback and prepare a corrected version if needed. Approval is separate from permission to publish. After authorized publication verify the public listing, first install and starter prompts. Record public URL, package version, commit and date. Keep the prior tested source to prepare a corrective update.
7. For updates repeat validation and upload a new ZIP to the existing listing. Recheck migration options before committing to any server integration.

## Demonstration script

Start Last Dispatch, request a record, ask a colleague about a topic outside their remit, compare a “what if” question with a commitment, request a recap, submit a short handover, and answer each objection separately. Show the quoted review and unscored retry. In a separate chat start The Partner Request and confirm the fictional label. Never show a real inbox, credentials or player data.

## Suggested announcement after release

What would you do with twelve kits on hold and one inspection slot? Data Governance Lab gives you a fictional assignment, colleagues to question and a decision to defend. Try Last Dispatch, then tackle a board report, a migration deadline or an ethical reuse dilemma. Bring your own reasoning and use fictional information.

## Support and incident handling

Ask for version, client, case, a fictional reproduction prompt, expected behavior and observed result. Never ask for a workplace document. Record severity and reproduction steps. Prioritize leaks of participant data, invented obligations, impossible evidence requirements and unfair scoring. Retest the original interaction and a neighboring case after each fix. Check [the issue form](../.github/ISSUE_TEMPLATE/simulation.yml) before using it. Sensitive material should never be submitted publicly.
