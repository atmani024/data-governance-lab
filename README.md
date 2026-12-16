# Data Governance Lab

**The Antwerp truck leaves at 16:00. Twelve kits are on hold. You have one inspection slot and four workshops waiting. What do you do first?**

Practice a decision in a fictional organization using your own ChatGPT access. Ask colleagues questions, inspect records, commit resources, deliver a short recommendation and defend it twice. Finish with feedback tied to your actual decisions. Solo draft v0.1.0, no hosted service, API key, database or public listing. Your client's plan, tools and usage limits still apply.

## Get this draft

Download the [branch ZIP](https://github.com/atmani024/data-governance-lab/archive/refs/heads/rebuild/decision-lab.zip) and extract it, or run the following with repository access.

```sh
git clone --branch rebuild/decision-lab --single-branch https://github.com/atmani024/data-governance-lab.git
cd data-governance-lab
```

## Play without installing

1. From the extracted folder open `plugins/data-governance-lab/skills/run-lab/`. Attach `SKILL.md` and the three files inside `references/` to a fresh chat. Avoid reading the case file if you want the mystery.
2. Send **“Use the attached Data Governance Lab facilitator guide and resources. Start Last Dispatch. Show only the opening and wait.”**
3. If you prefer one attachment or plain text, run `python3 tools/build.py` from the repository root (Windows with Python launcher, `py -3 tools/build.py`). Attach or paste the entire generated `dist/PLAY.md` instead of the four files and use the same request. For custom play replace “Start Last Dispatch” with a prompt below.

## Install locally

Use a client with local plugin support. From the extracted repository root with a current Codex CLI, run these commands. Keep the checkout in place.

```sh
codex plugin marketplace add .
codex plugin add data-governance-lab@governance-practice --json
codex plugin list
```

Check for version 0.1.0. In a new session select Data Governance Lab and send **“Run Data Governance Lab. Start Last Dispatch.”**

On supported ChatGPT desktop clients, open the repository as a project, restart the app, open **Plugins Directory**, select the **Governance Practice** source and install **Data Governance Lab** if needed. Start a fresh chat with it selected. If local sources are unavailable, use the attachment route. The build also produces `dist/data-governance-lab.zip` for package inspection. It is not the GitHub source ZIP. No developer submission, workspace publication or MCP configuration is required for local play.

[OpenAI package and local installation guide](https://developers.openai.com/plugins/build/plugins) · [Skill guide](https://developers.openai.com/plugins/build/skills)

## Try a different job

- “Surprise me. Advanced. No hints.”
- “I’m the CDO of a Moroccan public agency. Let me practice turning a governance manifesto into decisions.”
- “Give me a French clinic migration as project manager, PMP-style, guided.”
- “I’m a retail steward practicing DAMA metadata management. Coach only when asked.”
- “Regulation focus. Test whether a proposed reuse falls in scope. Use a labeled hypothetical if you cannot verify a current source.”

Any preferences can be omitted. Speak naturally. Ask for the records index, talk to a colleague, propose a theory, request a recap or commit to a move. Asking “what if” keeps the choice open. Say “Submit as final” with your work, then answer each challenge. Ask for a checkpoint before leaving a long session.

## Limits and next milestones

Distributed files contain spoilers. Generated facts and conversation state rely on the model. A checkpoint helps with continuity but cannot restore a lost hidden case. No cross-chat memory guarantee, secure exam, legal advice, PMI credit or certification. Use fictional data only. Regional context alone never triggers an external requirement. A current legal claim needs primary-source verification. Named rules without verification require an explicit fallback choice.

Run `python3 -m unittest discover -s tests -v` with Python 3.9+ from the root. No third-party dependencies. Offline checks cover data and packaging. Next steps are clean desktop play, independent runs of the [behavior probes](tests/PLAYTEST.md), then calibration against two practitioners' alternative answers before adding more authored cases. Consider durable state only if real runs show a need.

[Review and design decisions](docs/review.md) · [Case and state contract](plugins/data-governance-lab/skills/run-lab/references/contract.md) · [Original design archive](history/)
