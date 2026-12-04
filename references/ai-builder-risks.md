# AI-assisted builder risks `[extension, not from the textbooks]`

The textbooks assume human-written code and teams. A builder who vibecodes with AI changes the risk profile: construction is cheap and fast, so the scarce resources shift to validation, integration, attention and judgment. This file adds risks specific to that mode, each mapped to the textbook framework that handles it.

## Contents
- How the cost curve shifts
- Risk list with early warnings
- Estimating AI-assisted work
- Definition of done for AI-built software
- Validation tactics

## How the cost curve shifts

| Activity | Traditional | AI-assisted | Consequence |
|---|---|---|---|
| Writing code | slow | fast | Estimates based on lines of code or typing time mislead |
| Understanding code you did not write | moderate | high | Maintenance and debugging dominate |
| Integration, deploy, auth, payments, third-party quirks | moderate | high and uneven | Still the schedule killers; AI helps less than it feels |
| Specifying what to build | fast to skip | fatal to skip | AI builds the wrong thing very fast (G2) |
| Testing and review | often skipped | must be deliberate | Defect amplification arrives sooner (Pressman reviews) |
| Starting new projects | friction | near zero | Portfolio overload (G5) |

The planning rule that follows: spend the saved coding time on validation and definition, not on more projects.

## Risk list

Rate each with likelihood and impact for the specific project.

1. **Specification drift.** AI produces plausible features nobody asked for; scope grows silently. Early warning: features in the repo missing from the written Must list. Mitigation: freeze the written spec; reject unrequested changes in review. Source: Sommerville requirements, H&C project evaluation scope.
2. **Comprehension debt.** The builder cannot explain or safely modify generated code. Early warning: afraid to touch a module; fixes produce new bugs. Mitigation: require a 5-line summary per module; refactor to small units; tests as the safety net. Source: Pressman risk and SCM maintenance, testing.
3. **Demo-ware gap.** Happy path works; error handling, auth, data validation, empty states, deploy do not. The last 20 percent takes about 60 percent of the time. Mitigation: schedule deploy and auth first; definition of done lists error states. Source: H&C monitoring and control 99 percent syndrome; Pressman testing.
4. **Cost per user.** Model calls, tokens, hosting, third-party APIs scale with usage and can exceed revenue or budget. Mitigation: compute cost per active user per month at 10, 100, 1000 users before building; set provider spending caps and alerts; cache, batch, use smaller models where acceptable. Source: H&C project evaluation economic assessment, NPV, payback.
5. **Output quality is non-deterministic.** AI features have failure modes that unit tests do not catch. Mitigation: an eval set of 20 to 50 real examples with expected behavior and a pass threshold; log failures; human fallback. Source: Pressman validation testing.
6. **Provider and model drift.** Model deprecation, price change, rate limits, outages, policy changes. Mitigation: abstraction layer, pin versions, fallback provider, budget for migration. Source: H&C risk "shortfalls in externally furnished components".
7. **Security and privacy.** Generated code may have injection flaws, exposed keys, weak auth, insecure defaults; user data sent to third parties. Mitigation: secrets management, dependency audit, minimal data retention, review auth and data deletion paths manually. Source: Pressman non-functional requirements, reviews.
8. **Dependency sprawl.** Many libraries and services added by the model; build breaks on upgrades. Mitigation: dependency budget, lockfile, pinned versions. Source: Pressman SCM.
9. **Context loss across sessions.** AI loses track of prior decisions; the codebase becomes inconsistent. Mitigation: a short architecture and decisions file in the repo; commits per task. Source: Pressman SCM, architecture documentation.
10. **Platform dependency.** App store review, domain verification, payment provider onboarding, OAuth app approval can take days or weeks. Mitigation: start approvals on day 1; they are on the critical path. Source: H&C planning and risk CPM.
11. **Attention fragmentation.** Easy starts produce many half-built projects. Mitigation: WIP limit, parking lot, killing policy. Source: H&C project evaluation portfolio; K&W BCG matrix.
12. **Vanity metrics.** Demos, stars and views substitute for users and revenue. Mitigation: define a single outcome metric at G1. Source: H&C project evaluation measures of effectiveness.

## Estimating AI-assisted work

- Split estimates into: specify (human), generate (AI), understand and review (human), integrate and deploy (mixed), test (mixed), user feedback loop (human, waiting time).
- Typical failure: estimating only "generate". A fair first guess is that generate is 15 to 25 percent of the total for a product-grade build; the rest is the other activities.
- Waiting time is real: approvals, user replies, DNS, store review. Add them as activities with duration but no effort, on the critical path.
- Calibrate with the builder's own history, not with an AI's confidence.

## Definition of done for AI-built software

1. All Must acceptance tests pass.
2. Deployed at a stable URL or store build, not just local.
3. At least 5 smoke tests automated; AI features have an eval set with pass rate recorded.
4. Secrets out of the repo; spending cap set; error monitoring on.
5. A real user has completed the core task without help.
6. README with setup, architecture decisions and known issues.
7. Tagged release baseline.

## Validation tactics

Prefer the cheapest test that could prove the idea wrong:
- 5 conversations with target users about the problem (not the product).
- A landing page with a clear promise and a waitlist or pre-order; 100 targeted visits as a first signal.
- Concierge test: do the service manually for 3 users.
- Wizard of Oz: front end looks automated, back end is you.
- Pre-sell: a paid commitment beats any amount of compliments.
- For internal tools, treat the evaluator or the first real user as the customer and ask for their acceptance criteria up front.
