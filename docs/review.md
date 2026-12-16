# What changed and why

## Evidence from the repository

Reviewed main at 6bb4b7b and the separate [prototype draft #1](https://github.com/atmani024/data-governance-lab/pull/1), including its [pilot notes](https://github.com/atmani024/data-governance-lab/blob/prototype/first-banking-case/cases/01-two-numbers/pilot-log.md). The notes summarize partial excerpts. Missing interviews cannot be counted for or against the learner.

| Observation | Product decision |
|---|---|
| Main separates generator, evidence, stakeholders and evaluator across prompts. Coach and several templates are empty. No executable handoff enforces which version of a fact is authoritative. | Archive these materials unchanged. One facilitator reads one fixed case. Distinguish case facts, testimony and the player's claims. |
| Pilot 1 opened well and the engineering objection elicited the distinction between approving a rule and implementing it. But Sofia disclosed a gap, E06 came with interpretation, and feedback assumed the dashboard was intended to implement Finance logic. | Preserve open inquiry and defense. Neutral titles, scoped testimony and literal releases. A target state cannot prove past intent. |
| Pilot 2 preserved €2.05m, €1.84m and €1.92m, handled Nora's knowledge limit and separated challenges. The 4.275/5 calculation was sound. Yet discovery lost credit for unavailable commissioning evidence. | Test conditional action explicitly. Require evidence for each deduction as well as each strength. A precise total cannot rescue a bad criterion. |
| The prototype already patched several failures. Its generated prompt still requires an initial menu even for a supplied brief, exposes the same weighted dimensions across roles and leaves consequences largely to executive questioning. Its logical schema references fact IDs without an explicit fact registry. | Start directly, compose role and task, bind conclusions to record IDs, and resolve a consequential choice before review. Four observable anchors replace decimal precision. |

## Hypotheses to test

The fixed case may reward confidence more than discovery if a player guesses a good batch. Score evidence separately from outcome. A time-poor player may interpret a simulated deadline as wall-clock time, so chat length consumes no resources. Generated cases may cluster around familiar incidents, privilege executive rhetoric or leak through document titles. Test repeated draws and terse submissions across languages. No evidence yet establishes learning transfer or consistent grading.

## Product and architecture

The unit of practice is one consequential decision with a short work product. The player chooses or accepts a mandate, investigates through any accessible path, commits a scarce resource, responds to its effects, submits, faces two separate objections, then reviews and can retry. Coaching changes assistance. Difficulty changes competing objectives. Regulatory focus changes the reasoning task. None grants additional authority.

One skill handles turns, testimony, release and feedback. The contract specifies portable case fields, public projection, recovery and regulatory gate. The studio creates variants. Dispatch is independent JSON and can move to another facilitator. Python builds the package and standalone edition and checks fixtures locally. It is never required in the conversation. The supported compatibility manifest keeps installation simple. An application could later store immutable cases, enforce role-specific views and replay events through a server. That brings hosting, identity, retention and maintenance costs. Try local exports and authored cases first. Server-side access boundaries alone would still leave scoring validity unproven.

## Skeptical walkthrough and acceptance

A player could inspect the same number of kits and still strand two extra workshops. The manifest now identifies which workshops, the bench explains the returns trade-off, and the decision distinguishes exploring, booking and manager sign-off. The change record leaves historical intent unresolved. A correct diagnosis alone cannot authorize release. Conversely, an alternative batch can earn full credit with supported priorities. The separate Lume fixture tests whether an anonymous baseline and identifiable scope change get different treatment under a dated fictional rule.

Accept a run only if the player can find every needed record without guessing a phrase, the opening preserves discovery, all figures reconcile after a commitment, both strategies are assessable, the role's limits hold, and every review row traces to actual work or an observable omission. Require a cited, scoped primary source for any current material external claim or a disclosed fallback. Require two distinct objections, no hidden-state recap and no total after missing context. Run [the transcript probes](../tests/PLAYTEST.md) before treating this as validated. Static tests cannot establish any model's adherence.
