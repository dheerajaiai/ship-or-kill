# ship-or-kill

A Claude skill that predicts why a software project will fail **before** it is built. It is made for solo developers and AI-assisted builders ("vibecoders") who are strong on tech but keep losing projects to planning problems: building before validating, a fuzzy end product, optimistic estimates, too many parallel projects, and no stopping rule.

It runs a structured pre-mortem using frameworks from standard textbooks on software project management, software engineering and management, computes the numbers with a bundled calculator, and returns a one-page brief that starts with a verdict.

## What you get

In chat, a short brief of about 600 words. On request, or as a document, a full brief with, in this order: verdict (GO, GO WITH CUTS, PAUSE, KILL), assumptions used, a six-gate scorecard, ranked risks with early warnings and contingencies, bottlenecks, pros and cons, a scoped MVP (MoSCoW), a P50/P80 schedule, and dated kill criteria.

## The six gates

| Gate | Question | Main tools |
|---|---|---|
| G1 Idea validation | Is there a real, reachable user with this problem? | business case, market risk, NPV and payback |
| G2 Product definition | Can the finished product be described and tested? | SMART goals, MoSCoW, acceptance tests |
| G3 Technical plan | Where is the uncertainty, and how is it spiked? | approach selection, architecture decisions, AI cost and eval plan |
| G4 Estimate and schedule | How long, realistically? | PERT, Monte Carlo, CPM, COCOMO sanity check |
| G5 Capacity and portfolio | Does it fit beside everything else? | load ratio, WIP limit, BCG-style ranking |
| G6 Risk, control, kill rules | What kills it, and when do you stop? | Boehm top 10, RMMM, earned value, SCM, reviews, tests |

Gates run in order and stop at the first RED.

## Personalization

The skill ships with no personal data. At run time it builds a Builder Profile from, in order: memory or profile content already in context, past-chat search (if the host provides it), the current message, and an adaptive interview as a fallback: the skill keeps asking rounds of high-value questions until every decision-critical input is known, and only then issues a verdict with a confidence level (High, Medium, or PROVISIONAL if the user cannot answer). It derives a personal slip multiplier from your estimate history and names your recurring failure pattern in the brief. Details are in `references/personalization.md`.

## Install

**Claude Code**

```bash
git clone https://github.com/dheerajaiai/ship-or-kill.git ~/.claude/skills/ship-or-kill
```

**Claude.ai or Claude desktop**: download `ship-or-kill.skill` from the latest [release](https://github.com/dheerajaiai/ship-or-kill/releases) and upload it under Settings, Capabilities, Skills.

To update a Claude Code install, run `git pull` inside `~/.claude/skills/ship-or-kill`. The calculator needs Python 3.8 or newer and no packages.

Then ask something like: "I want to build an AI resume tailor with Stripe and a Chrome extension. 10 hours a week, 6 weeks. Should I?"

## Calculator

`scripts/premortem_calc.py` uses only the Python standard library.

```bash
python scripts/premortem_calc.py pert       --tasks tasks.json --slip 1.8
python scripts/premortem_calc.py montecarlo --tasks tasks.json --slip 1.8 --hours-per-week 12
python scripts/premortem_calc.py cpm        --tasks tasks.json
python scripts/premortem_calc.py cocomo     --kloc 12 --mode organic
python scripts/premortem_calc.py risks      --risks risks.json
python scripts/premortem_calc.py capacity   --projects proj.json --hours 12
python scripts/premortem_calc.py evm        --bac 100 --pv 40 --ev 25 --ac 35
```

Input formats are documented in `references/gates.md`.

## Repository layout

```
SKILL.md                    entry point: workflow, gates, output rules
references/
  personalization.md        profile fields, intake, calibration, failure patterns
  gates.md                  question sets, red flags, thresholds, input formats
  frameworks-project-management.md       project management
  frameworks-software-engineering.md     software engineering
  frameworks-management.md               management
  ai-builder-risks.md       AI-era risks (outside the textbooks, labeled as such)
  brief-template.md         output template and style rules
scripts/premortem_calc.py   deterministic calculator
tests/                      calculator unit tests and trigger queries
evals/                      behavior cases and graders (claude plugin eval layout)
```

## Tests

```bash
python -m unittest discover -s tests
claude plugin eval . --runs 2 --allow-tools Bash Write Edit Read --no-publish
```

The first runs the calculator tests (also run on every push). The second runs the behavior evals; each run uses your Claude usage.

## Evaluation

Six behavior cases, each run with and without the skill (single run per arm, LLM-judged, so treat differences of one assertion as noise). First full pass, before the fixes in 0.2.0:

| Case | With skill | Without |
|---|---|---|
| calculator correctness | 1.00 | 0.67 |
| portfolio overload | 1.00 | 0.71 |
| unattended run (must be PROVISIONAL) | 1.00 | 0.40 |
| returning user, full profile | 0.80 | 0.80 |
| vague idea | 0.71 | 0.71 |
| new idea, over-scoped | 0.12 | 0.62 |

The last row exposed a real flaw: the interview loop asked five questions and gave no verdict. Interview replies now open with a provisional verdict and the findings already clear. After that fix and a word budget for the short brief, the weak cases scored 1.00 (vague idea, 2 runs), 0.88 to 1.00 (new idea, 2 runs) and 1.00 (returning user, 3 runs, 628 to 669 words). A full rerun of all six cases after the final edits has not been done. Raw results are not committed.

## References

- Hughes, B. and Cotterell, M. *Software Project Management*. McGraw-Hill.
- Pressman, R. S. *Software Engineering: A Practitioner's Approach*. McGraw-Hill.
- Sommerville, I. *Software Engineering*. Pearson.
- Koontz, H. and Weihrich, H. *Essentials of Management*. McGraw-Hill.

Frameworks are summarized in original wording; no textbook text is reproduced. Probabilities, slip multipliers and thresholds marked `[extension]` are heuristics, not textbook material. This tool supports planning decisions; it is not financial, legal or investment advice.

## License

MIT. See `LICENSE`.
