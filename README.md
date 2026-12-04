# ship-or-kill: project pre-mortem skill for Claude, Codex, Cursor and Gemini CLI

**ship-or-kill tells you whether to build your project, before you build it.** Free, open source AI agent skill that tells you whether to build your side project, startup idea or MVP: a GO, GO WITH CUTS, PAUSE or KILL verdict with realistic estimates, risks and stop rules.

[Website](https://dheerajaiai.github.io/ship-or-kill/) | [Download .skill](https://github.com/dheerajaiai/ship-or-kill/releases/latest/download/ship-or-kill.skill) | [Download .zip](https://github.com/dheerajaiai/ship-or-kill/releases/latest/download/ship-or-kill.zip) | [SKILL.md](SKILL.md) | [Releases](https://github.com/dheerajaiai/ship-or-kill/releases)

It is made for solo developers, indie hackers and AI-assisted builders ("vibecoders") who are strong on tech but keep losing projects to planning problems: building before validating, a fuzzy end product, optimistic estimates, too many parallel projects, and no stopping rule.

It runs a structured pre-mortem using frameworks from standard textbooks on software project management, software engineering and management, computes the numbers with a bundled calculator, and starts every answer with a verdict.

## Quick install

**Claude Code**

```bash
git clone https://github.com/dheerajaiai/ship-or-kill.git ~/.claude/skills/ship-or-kill
```

**OpenAI Codex**

```bash
git clone https://github.com/dheerajaiai/ship-or-kill.git ~/.agents/skills/ship-or-kill
```

**Cursor**

```bash
git clone https://github.com/dheerajaiai/ship-or-kill.git ~/.cursor/skills/ship-or-kill
```

**Gemini CLI**

```bash
git clone https://github.com/dheerajaiai/ship-or-kill.git ~/.gemini/skills/ship-or-kill
```

**Skills CLI (many agents)**

```bash
npx skills add dheerajaiai/ship-or-kill -g
```

**Claude.ai or Claude desktop app:** download [ship-or-kill.skill](https://github.com/dheerajaiai/ship-or-kill/releases/latest/download/ship-or-kill.skill) and upload it under Settings, Capabilities, Skills.

**Any other AI chat app:** download the [.zip](https://github.com/dheerajaiai/ship-or-kill/releases/latest/download/ship-or-kill.zip), attach `SKILL.md` and the `references` folder files, and ask it to follow `SKILL.md`. The calculator only runs if the app can execute Python.

Tested with Claude Code. Other agents read the same `SKILL.md` format but have not been tested. To update a cloned install, run `git pull` inside its folder. The calculator needs Python 3.8 or newer and no packages.

Then ask something like: "I want to build an AI resume tailor with Stripe and a Chrome extension. 10 hours a week, 6 weeks. Should I?"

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

Behavior cases run with `claude plugin eval` and judged by a model, so treat a difference of one assertion as noise.

| Case | Score | Runs |
|---|---|---|
| calculator correctness | 1.00 | 2 |
| unattended run (must be PROVISIONAL) | 1.00 | 2 |
| vague idea | 1.00 | 2 |
| portfolio overload | 1.00 | 3 |
| returning user, full profile | 1.00 | 3 |
| new idea, over-scoped | 0.96 | 3 |

The first three rows were run before the last small wording edit. Short answers target about 600 words but often run to 700 to 780. In a triggering test of 20 requests (one run each, on one machine), the skill started on 10 of 10 that should start it and on 0 of 10 that should not; the description was tuned on those same requests.

## FAQ

### What is ship-or-kill?

ship-or-kill is a free, open source agent skill (a SKILL.md folder) that runs a pre-mortem on a software project before you build it and answers with GO, GO WITH CUTS, PAUSE or KILL.

### Who is it for?

Solo developers, indie hackers and AI-assisted builders who can code a demo quickly but lose projects to weak validation, vague scope, optimistic estimates or too many parallel builds.

### How do I install it?

In a coding agent, clone the repository into the agent's skills folder. In Claude.ai or the Claude desktop app, download ship-or-kill.skill from the latest release and upload it under Settings, Capabilities, Skills.

### Which AI apps does it work with?

It is built and tested with Claude Code. It uses the standard SKILL.md format, so Codex, Cursor, Gemini CLI and other agents that read that format can load it, but it has not been tested on them.

### How do I use it?

Describe your project and ask a plain question, for example: I want to build an AI resume tailor, 10 hours a week, 6 weeks. Should I?

### Is it free?

Yes. It is MIT licensed. You only pay for whatever AI app you run it in.

### Does it send my data anywhere?

The skill contains no personal data and its calculator runs locally with the Python standard library. Your conversation is handled by the AI app you use.

## References

- Hughes, B. and Cotterell, M. *Software Project Management*. McGraw-Hill.
- Pressman, R. S. *Software Engineering: A Practitioner's Approach*. McGraw-Hill.
- Sommerville, I. *Software Engineering*. Pearson.
- Koontz, H. and Weihrich, H. *Essentials of Management*. McGraw-Hill.

Frameworks are summarized in original wording; no textbook text is reproduced. Probabilities, slip multipliers and thresholds marked `[extension]` are heuristics, not textbook material. This tool supports planning decisions; it is not financial, legal or investment advice.

## License

MIT. See `LICENSE`.
