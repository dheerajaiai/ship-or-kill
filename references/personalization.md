# Personalization protocol

The skill is shared, so it carries no user data. It learns the user at run time. The goal: the same idea gets a different brief for a different builder, and a returning user gets a brief that names their own track record.

## 1. Where to look, in order

1. Context already provided: memory files, a profile block, preferences, prior messages in this chat.
2. Past-chat tools, if the host has them (conversation search, recent chats). Query with content words, not meta words: project names, the domain of the idea, "hackathon", "MVP", "deadline", "abandoned", "stuck", "launch", "freelance". Open at most two chats. Treat the user's own turns as facts; treat Claude's past suggestions as suggestions, not decisions.
3. The current message and attached files.
4. The intake (section 3) for anything still missing that changes the verdict.

If no memory or chat tools exist, skip 1 and 2 without comment and go to the intake.

## 2. Builder Profile

Build this mentally or in the brief's assumptions block. Tag each field `stated`, `observed` (visible in history) or `assumed` (default used).

| Field | Why it matters | Default if unknown |
|---|---|---|
| Role and context (student, employed, freelancer, founder) | Sets real hours and external deadlines | assume part-time |
| Real weekly build hours | Capacity gate (G5) | 12 h/week |
| Live projects right now (active, stalled, parked) | WIP limit | assume 3 |
| Started vs shipped count, last 6 months | Base rate of finishing | assume 1 in 4 shipped |
| Typical estimate error (actual / estimated) | Slip multiplier | 1.8 known stack, 2.5 new domain |
| Stack strengths (AI coding, front end, automation) | Technical uncertainty (G3) | assume strong on AI-assisted coding |
| Weak spots (planning, testing, deploy, UX, selling, finishing) | Which gates to weight | assume planning, testing, selling |
| Money constraints (API budget, hosting) | Cost risk | assume under 50 USD/month |
| Goal for this project (learn, portfolio, income, startup, grade) | Decides what "success" means and when to kill | ask |
| Recurring failure pattern (named from history) | Pattern note, countermeasures | none |
| Working style (self-described) | Format of plan | direct, terse, no motivation |
| External accountability available (mentor, user, client) | Counters start-stop | assume none |

Style preferences already stored for the user (format, tone, length) override the defaults for presentation. The analysis itself stays honest regardless of style.

## 3. Interview: ask until the verdict is solid

Ask in rounds of 3 to 5 questions, highest decision value first, skipping anything memory or chat history already answers. After each round, re-check what is still unknown. Stop only when the checklist below is satisfied for every gate you will score, or the user declines. Challenge vague answers: ask for a name, a number, a date, or a past example.

### Round 1: baseline (always, unless known)
1. How many hours per week can you actually build in a normal week, and what competes (exams, job, other projects)?
2. List every project you are running or have stalled, with status. How many did you start in the last 6 months, and how many reached real users?
3. For the last project that missed its date: original estimate, actual, and what was cut?
4. What does success look like for this project in 8 weeks (users, revenue, grade, portfolio, learning), and who is the first named person who would use it?
5. What is the hard constraint: a date someone else owns, a money cap, a team of how many?

### Sufficiency checklist (per gate)
An item is satisfied only if stated or observed, not assumed. Ask for any that are missing and could change the outcome.

| Gate | Must know before scoring | Follow-up questions if missing |
|---|---|---|
| G1 | A named, reachable user; what they do today; evidence of demand (conversations, requests, payments); goal type (learn, portfolio, income, startup, grade); your edge | Name one person you can message today. What did they say when you described it? Has anyone paid for a similar thing? Who are the 2 closest alternatives and why would someone switch? |
| G2 | Core job in one sentence; the 5-minute happy path; what is out of scope; 3 acceptance tests; non-functional limits (cost, latency, accuracy, privacy) | Walk me through the user's first 5 minutes step by step. What would you refuse to build in v1? How will you know it works? |
| G3 | Which parts are new to you; chosen stack and hosting; third-party dependencies and approvals; AI model, cost per user, eval method; who runs it after launch | Which of auth, payments, mobile, real-time, data pipelines have you shipped before? What does one active user cost per month? What is the plan if the API changes or rate-limits you? |
| G4 | Task breakdown at the 2 to 8 hour level or enough to build one; three-point estimates; the user's own past estimate error; waiting times (approvals, replies); hard deadline | What were your last three estimates and actuals? Which steps depend on someone else's reply or approval? Is the date fixed by someone else? |
| G5 | Weekly hours; all live projects with remaining hours and deadlines; fixed obligations in the window (exams, hackathons, job); external accountability | What is due in the next 6 weeks besides this? Which project would you drop first? Who will check your progress weekly? |
| G6 | Biggest unknowns and who could block you; how progress is measured; testing and review availability; what would make you stop; budget cap | What is the single thing most likely to kill this? What number, on what date, would make you quit? Who will try it before launch? |

Mode adjustments: portfolio mode needs G5 complete before anything else; rescue mode needs G2, G4, G6 plus the original plan and current progress; post-mortem mode needs the timeline and what the user did when it started to slip.

### Stopping rules
- **Enough**: all critical items for the gates being scored are known. Say so in one line and proceed.
- **Diminishing returns**: if two consecutive rounds changed no gate colour and no number moved more than 10 percent, stop asking.
- **User opt-out or unattended run**: proceed with a PROVISIONAL verdict and list open questions plus the answer that would flip it.
- Do not interrogate for its own sake. A question that cannot change the decision is not asked.

## 4. Calibration

Planning-fallacy correction. Convert history into a multiplier:

- slip multiplier = mean of (actual duration / estimated duration) over the last 3 to 5 finished or abandoned projects, counting abandoned ones at their elapsed time at the point of abandonment, with a floor of 1.5.
- No history: 1.8 when the stack and domain are familiar, 2.5 when either is new, 3.0 when both are new and external integrations (payments, auth, mobile stores) are in scope. These are heuristics `[extension]`, in the spirit of reference-class forecasting; the textbook basis is the estimation chapters (H&C approach and estimation: subjective nature of estimation, Parkinson and Brooks laws).
- Apply the multiplier to the user's own estimate, then report P50 and P80 from the Monte Carlo run, not a single date.

Finish-rate correction: if the user shipped 1 of 5 recent projects, the base rate of finishing a new one is about 20 percent before any planning. The brief should state this plainly and show what must be true for this project to beat the base rate.

## 5. Failure pattern to countermeasure

Detect from history or self-report, then bake the countermeasure into the plan. Do not lecture; make it structural.

| Pattern | Typical signs | Countermeasure in the plan | Textbook basis |
|---|---|---|---|
| Builds before validating | No named user, "I'll find users after launch", tech-first pitch | G1 evidence gate: 5 conversations or a fake-door page before code. Prototype only for learning, timeboxed to 2 days | Pressman market risk; H&C prototyping (learning by doing, with danger of mistaking prototype for product) |
| Unknown end product | Vague nouns ("platform", "AI-powered X"), features appear as built | Written product statement, 3 acceptance tests, MoSCoW with a Won't list. No coding past day 1 without them | H&C project evaluation SMART, DSDM MoSCoW; Sommerville requirements engineering |
| Over-ambitious scope | Feature list longer than the schedule; "and also" | Cap MVP at 2 weeks of real hours; V/C ratio ordering (value over cost) of increments; each increment 1 to 5 percent of project | H&C approach and estimation incremental delivery, V/C ratio; Pressman coping with change |
| Estimation optimism | "A weekend", "should take 2 days" for work with integrations | Three-point estimates, slip multiplier, P80 date, explicit buffer, estimate by analogy to the user's own past tasks | H&C approach and estimation, planning and risk PERT; Pressman estimation |
| Too many parallel projects | 3+ active, context switching, everything 60 percent done | WIP limit, capacity table, forced rank (BCG-style: invest, harvest, park, kill) | H&C project evaluation portfolio; K&W BCG matrix; Brooks' law logic for splitting one person across work |
| Lazy or start-stop | Bursts then silence, avoids boring tasks, stalls at 80 to 90 percent | Tasks under 2 h, boring-but-critical work first (deploy, auth, data), a weekly demo to a named human, visible progress chart | H&C monitoring and control "99 percent complete" syndrome, ball charts, traffic lights; H&C people and teams Oldham-Hackman feedback and task identity; K&W Herzberg, Vroom |
| Finishing gap (demo-ware) | Works on the happy path only, no tests, no deploy, no docs | Definition of done includes deploy, 5 smoke tests, README, a user doing the task unaided | Pressman testing strategy, review techniques; H&C monitoring and control SCM |
| Shiny-object switching | New idea appears mid-build | Idea parking lot with a 2-week cooling period; a new project may start only when one finishes or is formally killed | K&W planning (policies decided in advance); H&C project evaluation strategic assessment |
| No stopping rule | Sunk-cost continuation | Dated kill criteria written at kickoff; decision review at 25 and 50 percent of schedule | H&C monitoring and control control cycle; K&W controlling |

## 6. What to say when the profile and the request conflict

If the user's stated plan contradicts their history (for example, "I'll finish this in a weekend" and three prior weekend projects ran six weeks), say so once, with the numbers, and show the corrected estimate. Do not soften it and do not repeat it.

## 7. Updating the profile

After a brief, if the host has memory and the user asks to save, store only stated facts: live projects, weekly hours, the chosen verdict, kill dates. Do not store inferred personality labels. Do not store health, finance or family details. At the next run, check the dated kill criteria: has the date passed, and what happened?
