# Project management frameworks

Summarized in original wording. Textbook: Hughes and Cotterell, *Software Project Management*. Each section ends with "Use it for" to connect to a solo builder's decisions.

## Contents
- Why projects fail, roles, skills
- Evaluation, objectives, Step Wise
- Approach selection and estimation
- Activity planning, risk, Monte Carlo, resources
- Control, EVM, SCM, contracts
- People, teams, communication, closure

## Why projects fail, roles, skills

- Project manager core skills: planning, scheduling, budgeting, risk management, stakeholder communication, leadership, and decision-making with data.
- Project vs programme: a programme is a group of projects managed together for benefits unavailable individually; a portfolio is the company-level set of projects.
- Organizational structure and culture shape which approach works: functional, matrix, projectized.
- Use it for: treating a personal list of projects as a portfolio with a limited budget of hours.

## Evaluation, objectives, Step Wise

**Management activities**: planning, organizing, staffing, directing, monitoring, controlling, innovating, representing.

**SMART objectives**: specific, measurable, achievable, realistic (or relevant), time-bound (and tangible). Sub-objectives allocate goals to individuals. A measure of effectiveness is a practical, objectively assessable test (for user satisfaction: repeat use, referrals, support tickets). Use it for: turning "make it good" into "5 users complete the task in under 3 minutes".

**Stakeholders**: anyone with an interest: users, clients, team, evaluators, platform owners. Modify objectives after stakeholder analysis (Step Wise 1.4).

**Business case**: benefits must outweigh costs; costs are development, setup and operation; benefits are direct, assessable indirect and intangible.

**Project evaluation**: assess from three angles: strategic (fit with long-term goals; programme and portfolio), technical (can it be built with available technology and skills), economic (is it the best use of money).

**Cost-benefit techniques**:
- Net profit = total income - total costs
- Payback period = time to break even; ignores value after break-even and time value of money
- ROI = average annual profit / total investment
- NPV = sum of discounted cash flows; accept if positive; discount rate reflects risk
- IRR = discount rate that makes NPV zero; compare to hurdle rate
- Profitability index = PV of future cash flows / PV of initial investment
- MIRR corrects IRR's reinvestment assumption
Use them for: a freelance or startup project where time has an opportunity cost.

**Risk evaluation**: draw a risk matrix per project; use higher discount rates for riskier projects; risk-adjusted comparisons.

**Management control**: data (raw) becomes information (processed) which is compared with plan, then corrective action. The control cycle repeats through the life of the project.

**Step Wise planning** (Hughes and Cotterell):
0 Select project; 1 Identify scope and objectives (objectives, authority, stakeholders, modify objectives, communication methods); 2 Identify infrastructure (strategic relation, standards, team); 3 Analyze characteristics (objective-driven vs product-driven, other characteristics, risks, process model, resource review); 4 Identify products and activities (product breakdown, flow, ideal activity network, dependencies); 5 Estimate effort per activity (bottom-up, revise plan to controllable activities); 6 Identify activity risks (quantify, plan reduction and contingency, adjust plan); 7 Allocate resources (resource requirements, allocation, schedule); 8 Review and publicize plan; 9 Execute plan; 10 Lower-level planning. Use it for: a one-hour checklist before any build. Steps 0 to 3 contain the major risks of the project; if you skip them, you are planning blind.

## Approach selection and estimation

**Uncertainty types**: product (requirements unclear), process (method unfamiliar), resource (skills, tools, staffing). Continuous requirement change and large size raise uncertainty and complexity.

**Process models**: waterfall (one-shot; clear requirements), V-model (validation at each step), spiral (risk-driven loops: objectives, alternatives, evaluate and prototype, plan next), prototyping (exploratory or experimental; dangers: users mistake prototype for product, control lost), incremental delivery (ship in steps), evolutionary delivery, agile (XP, Scrum, DSDM, Crystal, FDD, ASD, Agile Modeling).

**Rules of thumb**: high uncertainty means evolutionary; low uncertainty and complexity means one-shot; tight schedule means incremental or evolutionary; combine installation and construction strategies as needed.

**Incremental plan**: each step 1 to 5 percent of total; under one month, never over three; delivers user benefit; order by value-to-cost ratio. Benefits: early feedback, earlier benefit, less gold-plating. Costs: possible rework, integration overhead.

**Agile principles**: satisfy the customer by early and continuous delivery; welcome change; deliver frequently; motivated individuals; face-to-face communication; working software as the measure; sustainable pace; simplicity (maximize work not done); self-organizing teams; regular reflection.

**XP**: planning (user stories on cards, customer prioritizes, team estimates), design (KIS, CRC cards, spike solutions, refactoring), coding (pair programming, collective ownership), testing (unit tests automated, daily integration, customer acceptance tests).

**Scrum**: backlog, sprints (timeboxed), daily scrum, sprint review, retrospective; roles product owner, scrum master, team.

**DSDM**: timeboxing (2 to 6 weeks), MoSCoW prioritization, active user involvement.

**Estimation problems**: subjective, under- and over-estimation, political pressure. Parkinson's law: work expands to fill time. Brooks' law: adding people to a late project delays it. Overestimates cause slower delivery; underestimates cause quality cuts.

**Techniques**:
- Bottom-up: decompose to what one person does in 1 to 2 weeks; sum. Use when no historical data.
- Top-down: overall estimate from effort drivers; distribute by proportions (for example design 30, code 30, test 40 percent). Use with historical data.
- Expert judgment: from a knowledgeable person; bias risk.
- Analogy: find the closest past project by attributes; estimate effort by similarity. Euclidean distance: sqrt((It-Is)^2 + (Ot-Os)^2) over attribute differences (ANGEL tool example).
- Parametric: size times productivity, or COCOMO.
- Function points: weigh external inputs, outputs, inquiries, internal files, external interface files; adjust by complexity factors.
- LOC: component-wise estimate summed.

**Basic COCOMO**: effort E = a x (KLOC)^b person-months; duration D = c x E^d months. Organic (2.4, 1.05, 2.5, 0.38); semi-detached (3.0, 1.12, 2.5, 0.35); embedded (3.6, 1.20, 2.5, 0.32). Example: 32 KLOC organic gives E about 91 PM and D about 14 months. Reviewing any estimate: ask about size drivers, productivity rates, a comparable past project, and alternative estimates.

Use it for: never trust a single estimate; compare bottom-up with analogy and a parametric bound, and say where they disagree.

## Activity planning, risk, Monte Carlo, resources

**Activity planning goals**: feasibility check, resource allocation, cost and schedule, coordination, motivation. Project schedule in four stages: ideal activity plan, activity risk analysis, resource allocation, schedule production.

**Approaches**: activity-based WBS (list activities), product-based (PBS, products first), hybrid (most common). WBS follows work packages. Deliverables are tangible and verifiable; milestones are significant events (no duration).

**Network models and CPM**: precedence network (activities on nodes); forward pass computes earliest start and finish (ES, EF = ES + duration; at merges take the maximum EF of predecessors); backward pass computes latest finish and start (LF at merges takes the minimum LS of successors); float (slack) = LS - ES (or LF - EF); critical path = chain with zero float; it determines project duration. Free float, interfering float, total float. Shortening the critical path shortens the project; delay on it delays the project one-for-one. Gantt charts show schedule; slip charts and ball charts show progress.

**PERT**: three estimates per activity: optimistic a, most likely m, pessimistic b. Expected time te = (a + 4m + b) / 6; standard deviation s = (b - a) / 6; sum te along the path; variance adds. Probability of finishing by date uses the normal approximation with z = (T - TE) / sqrt(sum of variances). Caveat: PERT understates duration when parallel paths are near-critical (merge bias), which is exactly what Monte Carlo corrects.

**Risk**: see `frameworks-software-engineering.md` for full RMMM. Key items: definition (uncertain event with effect on objectives); categories (project, technical, business; known, predictable, unpredictable); reactive vs proactive strategies; steps: identify, analyze (probability, impact), rank, plan; Boehm top 10; questionnaire; risk exposure RE = P x C; qualitative impact descriptors on cost; risk planning options (acceptance, avoidance, reduction, transfer, contingency); RMMM plan. Example importance levels: software never completed or delivered (critical); medium: delivered late; budget exceeded more than 20 percent; low: small overrun, higher maintenance cost.

**Monte Carlo simulation**: quantitative risk analysis replaces single-point durations with distributions (triangular or PERT-beta from a, m, b), samples every activity many times (thousands), computes project duration and cost for each run, and reports the distribution: P50, P80, P90, probability of meeting a date, and criticality index (how often each activity is on the critical path). Use it for: converting "3 weeks" into "P50 4.5 weeks, P80 6 weeks".

**Resource allocation**: resource histograms show demand over time; smoothing (resource leveling) moves non-critical work within float to flatten peaks; critical-path-first priority; resource constraints may create new critical paths ("critical chains"); cost schedules per period.

Use it for: showing that the true bottleneck is the builder's own hours, not the tech.

## Control, EVM, SCM, contracts

**Four P's**: people (most important), product, process, project. Five-part commonsense approach: start on the right foot, maintain momentum, track progress, make smart decisions, conduct a postmortem.

**Control cycle**: plan, collect progress data, compare, decide corrective action, revise plan. Progress data: achievements against schedule and cost. The "99 percent complete" problem: partial completion is unreliable; use 0/100 rules, weighted steps, or milestones. Visualizing progress: Gantt with a timeline cursor, slip charts, ball charts (red, amber, green), timeline charts, traffic lights.

**Earned value analysis**: PV (BCWS), EV (BCWP), AC (ACWP). SV = EV - PV; CV = EV - AC; SPI = EV / PV; CPI = EV / AC. Forecasts: EAC = BAC / CPI; ETC = EAC - AC. Schedule compression: fast-tracking (do in parallel, adds risk) and crashing (add resources, adds cost; subject to Brooks' law).

**Software configuration management**: configuration items (code, documents, tests, models); baselines (approved version under change control); identification, version control, change control (request, evaluate impact, approve, implement, verify), configuration audit, status reporting; repository functions (integrity, sharing, tool and data integration, methodology enforcement). Use it for: git tagging, branches and release baselines; AI-generated changes are changes like any other.

**Contracts**: fixed price (customer knows cost; supplier motivated; changes expensive), time and materials (customer bears risk; low incentive), fixed price per unit (price per function point or feature; good for emerging scope). Tendering: open, restricted, negotiated; invitation to tender; evaluation; contract checklist (definitions, form of agreement, goods and services, timetable, payment, ownership, change procedures, warranty, termination). Contract management: progress reporting, decision points, change control. Use it for: freelance work, where scope-change clauses and acceptance tests protect the builder.

## People, teams, communication, closure

**Staff selection**: job specification, job holder profile, recruitment, selection (interviews, tests), references. **Motivation**: Maslow's hierarchy (physiological, safety, social, esteem, self-actualization), Herzberg's motivators and hygiene factors, Vroom's expectancy (expectancy x instrumentality x valence), Oldham-Hackman job characteristics (skill variety, task identity, task significance, autonomy, feedback) which together yield meaningfulness, responsibility and knowledge of results. Use it for: designing your own tasks so they have feedback and visible completion.

**Stress and ethics**: stress management (relaxation, time management, workload limits); ethical and professional concerns (honesty on estimates, competence, confidentiality).

**Teams**: group performance vs individual; coordination dependencies (shared resources, producer-consumer, task-subtask, simultaneity); team structures (democratic decentralized, controlled decentralized, controlled centralized); virtual teams; decision-making and its pitfalls; communication genres by stage (kick-off, status, review, closing); communication plan (who, what, when, how).

**Closure**: review requirements satisfaction, performance review, project documentation, lessons learned (postmortem), vendor audit, release resources, archive. Use it for: a 30-minute retrospective on every project, finished or killed, written into the profile.
