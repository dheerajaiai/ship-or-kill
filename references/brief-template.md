# Pre-mortem brief template

This is the full brief, for a saved document or when the user asks for it. Chat answers use the short brief in `SKILL.md` Step 4 (about 600 words).

Use this structure. Fill every section with specifics for this project and this builder. Delete a section only if it genuinely does not apply (for example, the pattern note when there is no history). Keep to one page when possible; move long tables to an appendix.

---

# Ship or Kill: [Project name]
*Date. Mode: new idea / portfolio / rescue / post-mortem.*

## Verdict
**[GO | GO WITH CUTS | PAUSE | KILL]** (exactly one): one sentence of why, naming the deciding gate.
**Confidence: [High | Medium | Low (PROVISIONAL)]**. State what remains unknown and which answer would flip the verdict.

## Assumptions used
- Stated: [what the user told us, with source: this chat, memory, past chat]
- Assumed: [defaults used, flagged so the user can correct them]

## Gate scorecard
| Gate | Status | Reason (one line) | Cheapest fix |
|---|---|---|---|
| G1 Idea validation | GREEN/AMBER/RED | | |
| G2 Product definition | | | |
| G3 Technical plan | | | |
| G4 Estimate and schedule | | | |
| G5 Capacity and portfolio | | | |
| G6 Risk, control, kill rules | | | |

## Top risks (ranked by exposure)
| # | Risk (if X then Y) | P | Impact | Exposure | Early warning | Mitigation / contingency |
|---|---|---|---|---|---|---|

Show the top 5 to 8. Tag the source when helpful: `[H&C: planning and risk]`, `[Pressman: risk and SCM]`, `[K&W: planning]`, `[extension]`.

## Bottlenecks
- Critical path: [activities, from CPM]
- Binding resource: [usually the builder's weekly hours, an approval, an API budget]
- Single points of failure: [one library, one provider, one person]

## Pros and cons
| Pros (specific to this project and builder) | Cons |
|---|---|

## Scoped MVP
- **Product statement**: For ... who ..., [name] is a ... that ... Unlike ..., it ...
- **Must / Should / Could / Won't**: lists. Must fits in 60 percent of capacity.
- **Done means**: 3 to 5 acceptance tests, plus deploy and a real user completing the core task.

## Schedule
- Effort: P50 [x h], P80 [y h]; with slip multiplier [m]
- Calendar: P50 [date], P80 [date]; deadline [date]; buffer [n days]
- Milestones: [M1 date: ...] [M2 date: ...]
- Next 14 days, concrete: [day-by-day or task list with hours]

## Kill and pivot criteria
- [Date, measurable condition, action] x 3
- Review checkpoints: 25 percent and 50 percent of schedule

## Pattern note (only with real history)
How this plan matches the builder's recurring pattern, and which structural guard in this plan addresses it. One or two sentences, with numbers from their history.

## Sources
Textbooks used and any outside references.

---

## Style rules for the brief

- Lead with the verdict; one sentence; no preamble.
- No motivation, no hedged option menus when a recommendation exists. Take a position and give the reason.
- Every claim about numbers cites the calculator output or states the input. Label guesses as guesses.
- Challenge weak assumptions directly: "The 2-week estimate ignores payments and store review. P80 is 6 weeks."
- If a gate is RED, the rest of the brief shortens to: why, the cheapest fix, and what would change the verdict.
- Match any stored style preferences from the user (format, length, tone). Never alter the substance of a verdict to please.

## Example verdict phrasing

- GO WITH CUTS: "Build the waitlist and the one core flow. Cut accounts, payments and the dashboard. P80 is 5 weeks at your 12 hours per week, which fits your date with 9 days to spare."
- PAUSE: "G1 is red. You named no user and no evidence. Spend 3 days on 5 conversations and a fake-door page, then re-run. Do not write code before then."
- KILL: "Load ratio is 1.4 with two projects already behind. This is the third active build. Park it in writing with restart condition: current project shipped to 3 users."
