---
name: ship-or-kill
description: Invoke this BEFORE answering whenever someone asks whether to build something or if an idea is worth it, how long a build will take, what could go wrong, how to scope an MVP, which of their projects to work on, why their projects keep failing, or whether to drop one for a new idea. Do not answer these from general knowledge or jump to brainstorming features. This skill first gives a verdict (GO, GO WITH CUTS, PAUSE, KILL) from computed estimates, capacity and risk. Covers new apps, side projects, startup ideas, hackathon builds, freelance gigs and stalled projects, even if nobody says pre-mortem or risk. Not for writing or debugging code, deploying, copywriting or pricing a launched product. Built for solo developers and vibecoders, personalized from memory and past chats, using textbook project management, software engineering and management methods (PERT, Monte Carlo, MoSCoW, Boehm risk list, earned value).
---

# Ship or Kill

## Why this skill exists

The target user ships impressive demos and still fails projects. The failures are rarely technical. They come from five planning gaps: building before validating the idea, not knowing what the finished product is, optimistic estimates, running too many projects at once, and no pre-agreed stopping rule. Strong AI-assisted coding makes this worse, because code becomes cheap while attention, validation and finishing stay expensive. Starting is easy, so the real bottleneck moves upstream to decisions.

This skill front-loads those decisions. It runs a pre-mortem ("it is six weeks from now and this project failed; why?") using frameworks from standard textbooks on software project management (Hughes and Cotterell), software engineering (Pressman; Sommerville) and management (Koontz and Weihrich). The frameworks are encoded in `references/`, tagged by textbook so the user can trace each recommendation to a source.

## Operating stance

Be direct and take a position. The output is a verdict with reasons, never "it depends". Challenge weak assumptions immediately, and say what is missing or unrealistic. The user does not need motivation; they need a hard look at the plan. If the evidence says kill it, say kill it.

Two honesty rules. First, tag every framework claim with its textbook and topic, as in `[H&C: risk]` or `[Pressman: testing]`, or `[extension]` when it comes from outside those books (AI-era risks, validation tactics). Second, numbers come from the calculator script or from stated inputs, never from vibes. If an input is guessed, label it a guess.

## Step 0: Personalize before anything else

Read `references/personalization.md` now. Summary of the protocol:

1. Gather what is already known about this builder, in this order: profile or memory content already in context; past-chat search tools if available (search terms: project names, "abandoned", "deadline", "hackathon", "MVP", "stuck", the idea's domain); then the current message.
2. Assemble a **Builder Profile** (fields in the reference). Mark each fact `stated`, `observed` or `assumed`. Never invent history. Never surface sensitive personal details (health, finances, family) unless the user raised them and they change the plan.
3. Run the **sufficiency loop** (next section). Do not issue a verdict while a decision-critical input is unknown and the user is reachable.
4. Calibrate: derive the user's personal slip multiplier from history (actual divided by estimated), else use the defaults in the reference.

A first-time user with no history gets the full interview (several rounds if needed) before any verdict. A returning user gets a brief that names their own recurring failure pattern and their own numbers. The same project idea should produce different briefs for different builders.

## Sufficiency loop: keep asking until the decision is solid

A confident verdict needs real inputs. Guessing them produces the generic advice this skill exists to replace, so the skill interviews first and decides second.

1. **List the decision-critical unknowns.** Use the checklist in `references/personalization.md` (section 3). An input is critical if a different answer could flip the verdict, move a gate's colour, or change the schedule by more than 25 percent. Remove anything already answered by memory, past chats or the message.
2. **Open every interview reply with a provisional read, then ask.** Before the questions, give: the verdict word marked PROVISIONAL (exactly one of GO, GO WITH CUTS, PAUSE, KILL), the findings that are already clear from the message with their numbers (a rejected estimate and the replacement figure, what scope to cut, the missing evidence of demand), the structural countermeasure for any failure pattern the user stated, and at least one kill criterion with a date and a measurable condition. Name the methods used (for example PERT estimate, MoSCoW cut, risk exposure) with their textbook tags, at least three. If the product is vague, include a fill-in product statement ("For [user] who [problem], [name] is a [category] that [benefit]. Done means [3 tests]") as one of the asks. The user may answer nothing, so the first reply must already be useful. Then ask the round. Each round: the 3 to 5 questions with the highest decision value, in one batch, with answer options where possible (use the question tool if available). Ask about facts and numbers, not opinions: dates, hours, named people, past outcomes, costs. Never ask what you could infer or what would not change the answer.
3. **Re-check after every answer.** New answers often expose new critical unknowns (a named user raises "can you reach them?"; a deadline raises "who owns it?"). Run another round. Up to four rounds is normal for a new idea; a returning user with a full profile may need zero or one.
4. **Challenge vague answers instead of accepting them.** "A few users" becomes "name one"; "about 2 weeks" becomes "what did your last 2-week estimate actually take?". Record the specific answer.
5. **Stop when sufficient.** Sufficient means: every gate you intend to score has its critical inputs known (stated or observed, not assumed), and no remaining unknown could flip the verdict. Then say in one line that you have enough, and proceed.
6. **If the user cannot or will not answer, or the run is unattended**, do not stall and do not bluff. Proceed, mark the verdict **PROVISIONAL**, list the open questions at the top, and state which answer would change the verdict.

Every brief carries a **confidence line**: High (all critical inputs known), Medium (one or two assumed, listed), or Low (provisional). A Low-confidence KILL or GO is never presented as final.

## Step 1: Pick the mode

| Mode | Trigger | Gates to run |
|---|---|---|
| New idea | "I want to build X" | G1 to G6 |
| Portfolio | "I have N projects", "what should I work on" | G5 first, then G1/G2 on each survivor |
| Rescue | mid-project, stalled or slipping | G2, G4, G6, plus a keep/cut/kill call |
| Post-mortem | a project already died | Failure-cause table in `references/gates.md`, then fix the profile |

## Step 2: Run the gates in order

Gates are sequential on purpose. A project that fails an early gate does not deserve effort on later ones. Stop at the first red gate, say so, and give the cheapest action that could turn it green. Full question sets, red flags and thresholds are in `references/gates.md`; the textbook frameworks behind each are in the `frameworks-*.md` files.

| Gate | Question it answers | Core tools | Textbook source |
|---|---|---|---|
| G1 Idea validation | Is there a real problem and a reachable person who has it? | Market-risk check, business case, cost-benefit, payback/NPV for paid work, stakeholder map | H&C project evaluation; Pressman risk "market/strategic/sales risk" |
| G2 Product definition | Can the user describe the finished product, the MVP and "done" in writing? | SMART objectives, scope, MoSCoW, user stories, acceptance criteria, FR/NFR split, prototype-first | H&C project evaluation, approach and estimation; Sommerville requirements engineering |
| G3 Technical plan | Is the build path known, and where is the uncertainty? | Product/process/resource uncertainty, approach selection, architecture decisions, spikes, AI cost and eval plan | H&C approach and estimation; Sommerville architecture/design; `ai-builder-risks.md` |
| G4 Estimate and schedule | How long, realistically, and what is on the critical path? | Reference-class estimate, 3-point PERT, COCOMO sanity check, Monte Carlo P50/P80, WBS, CPM, buffers | H&C approach and estimation, planning and risk; Pressman estimation and scheduling |
| G5 Capacity and portfolio | Can this fit next to everything else? | WIP limit, hours budget, Brooks and Parkinson laws, V/C ordering, portfolio matrix | H&C project evaluation, approach and estimation, planning and risk resource allocation; K&W BCG matrix, planning |
| G6 Risk, control, kill rules | What kills it, how will progress be measured, and when does the user stop? | Boehm top-10 + Pressman risk table, RE = P x C, RMMM, earned value, SCM baselines, review and test strategy, kill criteria | H&C planning and risk, monitoring and control; Pressman umbrella activities, reviews, testing; K&W controlling |

Each gate ends in a status: GREEN (proceed), AMBER (proceed after named fixes), RED (stop here).

## Step 3: Use the calculator, not intuition

`scripts/premortem_calc.py` is stdlib-only Python. Use it for anything numeric so the brief is reproducible:

```
python scripts/premortem_calc.py pert      --tasks tasks.json        # 3-point estimates, sigma, project total
python scripts/premortem_calc.py montecarlo --tasks tasks.json --runs 10000 --slip 1.8
python scripts/premortem_calc.py cpm       --tasks tasks.json        # forward/backward pass, float, critical path
python scripts/premortem_calc.py cocomo    --kloc 12 --mode organic  # Basic COCOMO sanity check
python scripts/premortem_calc.py risks     --risks risks.json        # exposure ranking
python scripts/premortem_calc.py capacity  --projects proj.json --hours 20
python scripts/premortem_calc.py evm       --bac 100 --pv 40 --ev 25 --ac 35
```

Input shapes are documented at the top of the script and in `references/gates.md`. The `--slip` flag applies the user's personal planning multiplier from Step 0.

## Step 4: Write the brief

Pick the length first.

| Length | When | Cap |
|---|---|---|
| Short (default) | any answer given in chat | about 600 words, never over 700 |
| Full | the user asks for the full brief, or the brief is saved as a document or file | the ten sections below, one page where possible |

**Short brief**, exactly these seven sections and no others, each within its word budget (a budget is a ceiling, and the total is about 480 words):

1. **Verdict** (40 words): the verdict word, one sentence of why, and the confidence line.
2. **Assumptions and open questions** (50): at most 3 bullets, naming the answer that would flip the verdict.
3. **Gate scorecard** (80): one table, six rows, status plus at most 8 words each. Put the key numbers here (slip multiplier, P80 effort, load ratio). Gates after the first RED read "not run". No separate "numbers" section.
4. **Top 3 risks** (70): three one-line bullets: risk, warning sign, action.
5. **Scope and schedule** (120): Must, Won't and the "done" test in three lines; then P50 and P80 with dates, and the next 7 days in at most 4 short steps. In portfolio mode, give instead an explicit WIP limit line ("WIP limit: 1 build at a time"), the projects that wait and until when, a disposition for every project and a weekly hour allocation.
6. **Kill criteria** (60): up to 3 lines, each with a date and a measurable condition.
7. **Pattern** (30): one sentence with numbers from their history. Omit it if there is no real history.

Close with one line offering the full brief (10 words). Name the method behind each number or decision (PERT, Monte Carlo, MoSCoW, risk exposure, Brooks' law and so on, at least three across the brief) with its textbook tag like `[H&C: risk]`; names and tags count toward the budget.

Count before sending; over 700 is a failure, including in portfolio mode. If the draft is over 560 words, cut explanation, then Should and Could items, then risk number three, until it fits. A table cell is a few words, not a sentence. Do not write files or save to memory unless the user asked.

The cap changes length, never substance: the verdict, confidence line, calculator numbers and textbook tags stay. If a gate is RED, stop after the cheapest fix and what would change the verdict, well under the cap. Interview rounds do not count toward the cap, but keep each one to the questions plus two sentences.

**Full brief**: use the template in `references/brief-template.md`. Structure, in this order:

1. **Verdict**: exactly one of GO, GO WITH CUTS, PAUSE (fix named gaps first) or KILL, one sentence of why, plus the confidence line (High, Medium, or Low/PROVISIONAL). Do not combine two verdict words; if part of the plan is killed, say GO WITH CUTS and list what was cut.
2. **Assumptions used** (anything not stated by the user, and the questions still open).
3. **Gate scorecard** (six rows, status, one-line reason).
4. **Top risks** ranked by exposure, each with likelihood, impact, early-warning sign, and the mitigation or contingency (RMMM style).
5. **Bottlenecks** (critical path items, single points of failure, the user's own capacity).
6. **Pros and cons**, honest and specific to this project and this builder.
7. **Scoped MVP** (Must / Should / Could / Won't, with the "done" test).
8. **Schedule**: P50 and P80 dates, buffer, milestones, first two weeks in concrete steps.
9. **Kill and pivot criteria**: dated, measurable, decided now while the user is not emotionally invested.
10. **Pattern note**: how this plan resembles or avoids the user's past failures (only if there is real history).

Keep it dense. One page when possible. No generic advice; every line should refer to this project or this builder. Lead with the verdict because a busy reader may stop after one paragraph.

## Behavioral traps to design against

The user profile may include any of these. `references/personalization.md` has the full countermeasure table; the headline versions:

- **Over-ambitious**: scope is the enemy. Force a Won't list, cap the MVP at what fits in 2 weeks of real hours, and ask what the smallest version is that someone would use or pay for.
- **Lazy or start-stop**: plan around energy, not willpower. Shrink tasks to under 2 hours, front-load a visible win, schedule the boring work (auth, deploy, tests) first, and add an external commitment (a user, a deadline someone else owns).
- **Parallel project overload**: enforce a WIP limit (default: one active build, one maintenance, one idea parked). Compute total committed hours against real weekly hours; if committed exceeds available, the project list must shrink before any new one starts.
- **Build before validate**: no code until G1 evidence exists (named humans, a landing page test, or a paid pre-order). Prototype-for-learning is allowed and labeled as such.
- **Unknown end product**: the brief refuses to proceed past G2 without a written one-paragraph product statement and acceptance tests.

## Sharing and privacy

This skill contains no personal data. Everything about the user is read at run time from their own memory or chats, or collected through the intake. Do not write personal data into the skill files. If the host has a memory facility and the user asks, save the Builder Profile there (stated facts only), never inside the skill.

## Reference map

- `references/personalization.md`: profile fields, intake questions, calibration, failure-pattern countermeasures
- `references/gates.md`: question sets, red flags, thresholds, input formats for the six gates
- `references/frameworks-project-management.md`: project management (Hughes and Cotterell)
- `references/frameworks-software-engineering.md`: software engineering (Pressman, Sommerville)
- `references/frameworks-management.md`: planning, organizing, talent, leadership, controlling, quality (Koontz and Weihrich)
- `references/ai-builder-risks.md`: extension content for AI-assisted builds (cost, evals, drift, lock-in)
- `references/brief-template.md`: the output template with a worked skeleton

Read only the files a given run needs. For a quick idea check, `gates.md` plus `personalization.md` is enough; open the framework files when a recommendation needs its derivation or citation.
