# Data Governance Lab

<img src="plugins/data-governance-lab/assets/lab.png" width="88" alt="Data Governance Lab flask with three connected nodes">

**The Antwerp truck leaves at 16:00. Twelve kits are on hold. Four workshops are waiting. You have one inspection slot. What do you do first?**

A skills-only ChatGPT practice lab. Question colleagues, compare records, commit scarce resources, hand over a decision and defend it twice. The debrief ties feedback to your own actions. **v0.2.0 is a development preview.** No server, API key, database or public listing. Your client's tools and plan limits apply.

## Pick an assignment

| Ask for | Your job | Decision |
|---|---|---|
| Last Dispatch | Dispatch steward | Which kits get checked before departure? |
| Two Numbers, One Board | Banking consultant | How should one analyst day be spent before close? |
| The Empty Catalogue | Governance lead | Which adoption pilot deserves a squad? |
| Ninety Days to Govern | CDO | How should a regional network spend MAD 300,000? |
| The Migration Deadline | Project manager | What can a clinic deliver in one shift? |
| The Second Purpose | AI governance lead | How should a housing team route ten visits? |
| The Partner Request | Project manager | Does a late change fall within a fictional municipal rule? |

Or say “Surprise me”, “Guide me through a DAMA lineage exercise in French retail”, “Je veux défendre une charte de gouvernance en tant que CDO au Maroc” or “أريد أن أتدرب على معالجة مشكلة في جودة البيانات في قطاع التأمين”. Preferences are optional. Language support is model-dependent.

## Try it without installation

If you have the standalone PLAY.md, attach it to a new ChatGPT chat and say **“Use this facilitator guide. Show me the case library and wait.”** For an immediate start replace the second sentence with **“Start Last Dispatch.”** Avoid opening the attachment in advance if you want to avoid spoilers.

To build it, [download and extract this branch](https://github.com/atmani024/data-governance-lab/archive/refs/heads/rebuild/decision-lab.zip) or run the commands below with repository access.

```sh
git clone --branch rebuild/decision-lab --single-branch https://github.com/atmani024/data-governance-lab.git
cd data-governance-lab
python3 tools/build.py
```

On Windows use `py -3 tools/build.py` from the extracted root. The build uses only Python's standard library. It writes `dist/PLAY.md` and `dist/data-governance-lab.zip`. Alternatively, attach SKILL.md, references/contract.md and references/dispatch.json from [run-lab](plugins/data-governance-lab/skills/run-lab) for the first case alone.

## Local plugin installation

From the checkout root with a current Codex CLI, keep the checkout in place and run:

```sh
codex plugin marketplace add .
codex plugin add data-governance-lab@governance-practice --json
codex plugin list
```

Verify version 0.2.0, then open a fresh session and select Data Governance Lab. On supported ChatGPT desktop clients, open this repository as a project, restart the app, open **Plugins Directory**, choose **Governance Practice**, and install **Data Governance Lab** if needed. If local sources are unavailable use the standalone route. The generated ZIP contains just the plugin and license, unlike the repository download. [Official packaging guide](https://developers.openai.com/plugins/build/plugins).

## How to play

Ask for a records index, request a document in your own words, interview a colleague or call a meeting. Ask “what if” to explore before committing. Say “recap” to see your notes or “checkpoint” before leaving. Provide your own decision and say “submit as final”. Answer one objection at a time. Ask for a retry or a learning note after review.

For hints select guided, on request (default) or independent. Time estimates describe session length. Chat turns never consume simulated hours. A generated case may drift, and a public checkpoint cannot recover a lost hidden case. Distributed resources contain spoilers. No secure exam, professional credit, persistent learner account or legal advice. Use fictional information only. Request regulation focus explicitly for scope practice. If a current source cannot be checked, use a dated exercise, an explicit hypothetical or a case independent of the claim.

## Develop and review

Use Python 3.12 and a virtual environment for authoring checks.

```sh
python3 -m pip install -r requirements-dev.txt
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/build.py
```

[Author a case](docs/authoring.md) · [Product scope](docs/product-specification.md) · [Case schema](schema/case.schema.json) · [Design review](docs/review.md) · [Behavior probes](tests/PLAYTEST.md) · [Pilot plan](tests/pilot.md) · [Release checklist](docs/release.md) · [Original materials](history/)

Next milestones are independent desktop and mobile play, rubric calibration, publisher verification and privacy/support review. No external publication has been authorized.
