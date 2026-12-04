# The six gates

Run in order. Each gate: questions to ask or answer, red flags, how to score, cheapest fix. Status is GREEN, AMBER or RED. Stop at the first RED unless the user explicitly wants the full scan.

## Contents
- G1 Idea validation
- G2 Product definition
- G3 Technical plan
- G4 Estimate and schedule
- G5 Capacity and portfolio
- G6 Risk, control and kill rules
- Post-mortem table
- Calculator input formats

---

## G1 Idea validation

Sources: H&C project evaluation (project evaluation, strategic, technical and economic assessment, business case); Pressman risk categories (business risk: market, strategic, sales, management, budget) `[Pressman: risk and SCM]`.

Ask:
- Who exactly has this problem? Name one real person or a specific group you can reach this week.
- What do they do today instead? What does it cost them in time or money?
- What evidence exists that they care: conversations held, requests received, existing paid alternatives, search demand?
- Will anyone pay, or is the goal learning or portfolio? (Both are valid, but they need different bars.)
- Why would you win against the existing alternative? What is the unfair advantage: distribution, domain access, speed?

Business risk checklist (Pressman): market risk (excellent product nobody wants), strategic risk (no longer fits your direction), sales risk (you cannot reach buyers), management risk (sponsor loses interest), budget risk (money or time commitment disappears).

Economic check for paid or startup projects `[H&C: project evaluation cost-benefit]`:
- Costs: development time valued at an honest hourly rate, hosting, API, tools, setup, operations.
- Benefits: direct (revenue), assessable indirect (time saved), intangible (portfolio value). Keep intangible benefits labeled; do not let them rescue a bad number.
- Payback period = years (or months) to recover investment. NPV = sum of cash flows discounted at the chosen rate; reject if negative at a rate reflecting the risk. Higher-risk projects get higher discount rates.

Red flags: "everyone could use it"; no named user; the plan starts with the tech stack; the pitch is a feature of an existing product; competition is "none".

Scoring: GREEN if at least one named reachable user and a pre-commitment (agreed to a trial, paid deposit, signed intent) or a clearly stated learning goal with a 2-week limit. AMBER if a named user but no commitment. RED if neither.

Cheapest fix: 5 customer conversations, a one-page fake-door landing page with a signup or pre-order, or a concierge version done by hand for 3 users. These cost days, not weeks.

---

## G2 Product definition

Sources: H&C project evaluation (SMART objectives, measures of effectiveness, stakeholders), H&C approach and estimation (prototyping, incremental delivery, DSDM MoSCoW, time-boxing); Sommerville requirements engineering (functional and non-functional requirements, elicitation, specification, validation, change) `[Sommerville: requirements]`.

The test: can the user complete this sentence without hand-waving?

"For [named user] who [problem], [product name] is a [category] that [key benefit]. Unlike [alternative], it [difference]. Done means [3 acceptance tests]."

Ask:
- What is the single core job the product does? Describe the 5-minute happy path as a numbered list.
- What is explicitly out of scope for v1? (The Won't list is the strongest signal of a real scope.)
- What are the non-functional requirements that can sink it: response time, cost per user, accuracy for AI output, security, privacy, uptime?
- Who are the stakeholders beyond the user: client, evaluator, teammates, platform owners?

SMART check on each objective: specific, measurable, achievable, realistic, time-bound. A goal such as "build a good AI assistant" fails on measurable; "answer 8 of 10 benchmark questions correctly by week 3" passes `[H&C: project evaluation]`.

MoSCoW `[H&C: approach and estimation DSDM]`: Must (without it, the product fails), Should (important, workaround exists), Could (nice), Won't this time. Rule: Must items fit in 60 percent of available time, leaving 40 percent for surprises, because estimation error and Parkinson's law both consume slack.

Incremental ordering `[H&C: approach and estimation V/C ratio]`: rank increments by value divided by cost; ship the best ratio first. Each increment 1 to 5 percent of total effort, under one month, delivers visible user benefit.

Red flags: features discovered while building; "AI-powered" without an input and output defined; no acceptance tests; goals with no number; a backlog longer than 20 items with no priority.

Scoring: GREEN if the product statement, happy path and 3 acceptance tests exist in writing. AMBER if statement exists but tests do not. RED if the user cannot say what finished looks like.

Cheapest fix: one hour writing the statement and tests with Claude; a paper or Figma-level mock of the 5-minute path.

---

## G3 Technical plan

Sources: H&C approach and estimation (choosing an approach: product, process and resource uncertainty; waterfall, V, spiral, prototyping, incremental, agile; rules of thumb); Sommerville architecture and design (architectural decisions, views, patterns, application architectures, implementation issues) `[Sommerville: design]`; `ai-builder-risks.md` `[extension]`.

Ask:
- Which parts are unknown to you: a new API, a new framework, mobile publishing, payments, auth, real-time, data you do not have?
- Is the requirement clear (use waterfall-ish planning), or is it a learning problem (use evolutionary prototypes)? Rule: high uncertainty means evolutionary; low uncertainty and low complexity means one-shot; tight schedule means incremental or evolutionary `[H&C: approach and estimation]`.
- Architecture choice in one sentence per decision: monolith vs services, hosted backend vs serverless, SQL vs document store, which model provider, where state lives. For each, name the alternative rejected and why.
- For AI features: cost per active user per month, latency budget, how output quality is measured (an eval set), failure behavior, what happens when the provider changes the model or rate-limits you.
- What is the deploy target and who operates it after launch?

Spike rule `[Pressman: agile, XP spike solutions]`: for each unknown, a timeboxed spike (half a day to 2 days) that answers one question. If a spike runs over, that is a finding about risk, not a reason to extend it silently.

Red flags: three or more new technologies at once; "I will figure out auth/payments later"; no eval plan for an AI output; hard dependency on one provider with no budget cap; real-time or mobile-store publishing with no experience.

Scoring: GREEN if unknowns are listed with spikes and the architecture fits on one page. AMBER if unknowns are known but unscheduled. RED if the plan depends on a technology never used, with no spike and a firm date.

---

## G4 Estimate and schedule

Sources: H&C approach and estimation (bottom-up, top-down, expert judgment, analogy, parametric models, COCOMO, function points; problems: subjectivity, Parkinson, Brooks), H&C planning and risk (activity planning, WBS, CPM, PERT, Monte Carlo); Pressman estimation and scheduling `[Pressman]`.

Method, in this order:
1. **WBS**: decompose until each leaf is 2 to 8 hours of work (one person, one sitting). Include non-coding work: design, data prep, tests, deploy, docs, user feedback sessions, bug fixing.
2. **Three-point estimate per leaf**: optimistic (a), most likely (m), pessimistic (b). PERT expected = (a + 4m + b) / 6; sigma = (b - a) / 6 `[H&C: planning and risk PERT]`.
3. **Reconcile with an independent estimate**: by analogy to the user's own past tasks, and for larger builds Basic COCOMO `[H&C: approach and estimation]`: effort (person-months) = a x KLOC^b; duration = c x effort^d; organic (2.4, 1.05, 2.5, 0.38). Use it as a sanity bound only; for AI-assisted work, lines of code lose meaning, so trust analogy and WBS first and let the discrepancy prompt a conversation.
4. **Apply the slip multiplier** from the profile.
5. **Monte Carlo** across leaves to get P50 and P80 `[H&C: planning and risk Monte Carlo]`. Commit to P80. Tell the user the P50 date is a coin flip.
6. **CPM**: forward pass (earliest start/finish), backward pass (latest), float = LS - ES; zero float marks the critical path `[H&C: planning and risk]`. Anything on the critical path gets the first and best hours.
7. **Buffer**: add explicit project buffer at the end rather than padding each task, because Parkinson's law eats task-level padding `[H&C: approach and estimation]`.

Laws to cite when relevant: Brooks' law (adding people to a late project makes it later; applies to adding collaborators and also to bolting AI-generated code you do not understand onto a late build); Parkinson's law (work expands to fill the time available).

Red flags: estimates in days for the whole project with no breakdown; no testing or deploy line items; "two weekends" for an integration-heavy scope; every task estimated at 1 or 2 hours; no float anywhere; a date chosen before the estimate.

Scoring: GREEN if P80 fits the deadline with 20 percent or more spare. AMBER if P80 fits only if scope is cut (name the cuts). RED if P50 already misses.

---

## G5 Capacity and portfolio

Sources: H&C project evaluation (project portfolio management, programme vs project, strategic assessment), H&C planning and risk (resource allocation, histograms, smoothing), H&C monitoring and control (four P's: people first); K&W planning (BCG matrix, Porter, strategic choices) `[K&W: planning]`.

Compute, do not guess:
- Available hours per week (realistic, after classes, job, sleep) x weeks to deadline = capacity.
- Committed hours = this project's P80 effort + the remaining P80 effort of every other live project + fixed obligations.
- Load ratio = committed / capacity. Above 0.8 is overcommitted; above 1.0 is impossible and one project must die.

Portfolio ranking (BCG-style, adapted): for each live project rate **value** (outcome if it ships) and **probability of finishing** (honest). Sort into: Invest (high value, high probability), Fix-then-invest (high value, low probability: needs scope cut), Harvest/maintain (low value, shipped), Kill or park (low both). Maximum one Invest project at a time for a solo builder; a second only if truly independent in time and attention.

WIP limit default: 1 active build, 1 in maintenance or user feedback, unlimited parked ideas on a list. A project is parked in writing with a restart condition.

Context switching cost: assume each switch costs 20 to 30 minutes of recovery and degraded quality; three projects in a day means the day is mostly switching.

Resource bottleneck check: list the scarce resources (the user's hours, API budget, a teammate, a mentor, a single machine, a platform approval) and mark which is the binding constraint. Resource histogram: plot hours per week per project; peaks at exam weeks, hackathons or work deadlines are where plans fail `[H&C: planning and risk resource histogram, smoothing]`.

Red flags: more than 2 active projects; load ratio over 0.8; a hackathon or exam in the same window; "I will do it at night"; every project 60 to 90 percent done.

Scoring: GREEN if load ratio is 0.6 or lower and WIP limit respected. AMBER if 0.6 to 0.8 or one WIP breach with a plan to close it. RED if above 0.8.

---

## G6 Risk, control and kill rules

Sources: H&C planning and risk (risk identification, analysis, planning, monitoring; Boehm top 10; PERT and Monte Carlo), H&C monitoring and control (control cycle, earned value, traffic light, SCM, contracts); Pressman reviews, testing strategy, SCM, risk management (RMMM) `[Pressman: reviews, Pressman testing, Pressman risk and SCM]`; K&W controlling `[K&W: controlling]`.

**Risk register.** For each risk: description in "if X then Y" form, category (project, technical, business; known, predictable, unpredictable), probability (1 to 5 or percent), impact (negligible, marginal, critical, catastrophic, or 1 to 5), exposure RE = P x C, mitigation (reduce chance), monitoring (the early-warning sign and who checks, when), contingency (what to do if it happens). This is the RMMM plan `[Pressman: risk and SCM]`. Rank by exposure and plan only the top 5 to 8.

Boehm's top 10 as a prompt list `[H&C: planning and risk]`: personnel shortfalls; unrealistic schedules and budgets; developing the wrong functions; developing the wrong user interface; gold plating; continuing stream of requirement changes; shortfalls in externally performed tasks; shortfalls in externally furnished components; real-time performance shortfalls; straining the limits of the technology.

Risk item categories (Pressman checklist): product size, business impact, customer characteristics, process definition, development environment, technology, staff size and experience. Early project questions in order of importance: committed sponsor, enthusiastic users, requirements understood, customers involved, realistic expectations, stable scope.

Strategy: proactive, not reactive `[Pressman: risk and SCM]`. Reactive ("I will think of something") is how most solo projects run and is the main reason for fire-fighting. Risk response options: avoid, reduce, transfer, accept, with contingency for the accepted ones.

**Control.** Decide now how progress will be measured:
- Earned value, lightweight `[H&C: monitoring and control]`: planned value PV (budgeted work scheduled), earned value EV (budgeted value of work actually done), actual cost AC. Schedule variance SV = EV - PV; cost variance CV = EV - AC; SPI = EV/PV; CPI = EV/AC; estimate at completion EAC = BAC / CPI. Run it weekly using hours as the unit of cost.
- Avoid the "99 percent complete" trap: a task is 0 percent or 100 percent done, with defined completion criteria, or use weighted milestones.
- Traffic lights: green on plan, amber slipping within buffer, red critical path hit.
- Configuration management `[Pressman: risk and SCM, H&C monitoring and control]`: baseline each release, branch and tag, record changes, never edit production without a commit. With AI-generated code, SCM is the only way to roll back when a generated change breaks something.
- Change control: new requirements go into a backlog with an impact note (hours added, what is dropped). Nothing is added to the Must list without removing something equal.

**Quality.** Reviews are cheaper than rework: defects found late cost many times more than defects found early `[Pressman: reviews cost impact of defects, defect amplification]`. A cheap formal review for a solo builder is a 30-minute walkthrough of requirements and design with one other person, and a pre-release checklist. Test strategy: unit first, then integration, validation against the acceptance tests from G2, then system tests; use white-box (basis path, cyclomatic complexity) on risky logic and black-box (equivalence partitions, boundary values) on inputs `[Pressman: testing]`. For AI features add an eval set.

**Kill and pivot criteria.** Written at kickoff, dated and measurable. Examples: "If by day 14 no user has completed the happy path unaided, stop." "If P80 slips past the deadline by more than 20 percent at the 50 percent mark, cut scope or stop." "If API cost per user exceeds X, change architecture or stop." Add a decision review at 25 and 50 percent of the schedule.

Scoring: GREEN if top risks have owners, early warnings and contingencies, there is a weekly control routine and kill criteria exist. AMBER if risks listed but no control routine. RED if no kill criteria and no way of measuring progress.

---

## Post-mortem table

For a dead project, classify the root cause, not the symptom:

| Symptom the user reports | Likely root cause | Gate |
|---|---|---|
| "Lost interest" | No user feedback loop, no accountability, boring-work-last scheduling | G1, G6 |
| "Ran out of time" | Underestimate, scope growth, or capacity overload | G4, G5, G2 |
| "Too complicated" | Unknown unknowns not spiked; wrong architecture for skill | G3 |
| "Nobody wanted it" | Skipped validation | G1 |
| "Kept changing my mind" | No written product statement, no change control | G2, G6 |
| "Got stuck at the end" | Deploy, auth, testing left to last; 99 percent syndrome | G4, G6 |
| "Another idea came up" | No WIP limit, no parking lot | G5 |

Output a corrected profile line: which pattern, which gate would have caught it, and the structural countermeasure for next time.

---

## Calculator input formats

`tasks.json` for pert, montecarlo, cpm:

```json
[
  {"id": "A", "name": "Landing page + waitlist", "o": 3, "m": 5, "p": 10, "deps": []},
  {"id": "B", "name": "Core flow", "o": 8, "m": 16, "p": 30, "deps": ["A"]}
]
```
Units: hours (or days, consistent). `o`, `m`, `p` are optimistic, most likely, pessimistic. `deps` lists ids that must finish first.

`risks.json`:
```json
[{"risk": "API cost spikes", "p": 0.4, "impact": 4, "category": "technical"}]
```
`p` is a probability 0 to 1, `impact` 1 to 5 where 5 is catastrophic (note: the Pressman risk table numbers impact the other way, 1 = catastrophic; the calculator uses 5 = worst so that larger exposure means worse).

`proj.json` for capacity:
```json
[{"name": "ProjectA", "remaining_hours": 60, "deadline_weeks": 4, "active": true}]
```
