# Software engineering frameworks

Summarized in original wording. Textbooks: Pressman, *Software Engineering: A Practitioner's Approach*, and Sommerville, *Software Engineering*.

## Contents
- Software, process, myths
- Agile
- Requirements engineering
- Requirements modeling
- Architecture and design
- Reviews and metrics
- Testing
- Umbrella activities: SCM, risk, maintenance

## Software, process, myths

- Software is engineered, not manufactured; it does not wear out but deteriorates through change; most software is still custom built. Changing nature: web and mobile apps, AI-intensive systems, cloud.
- Software process = framework of activities (communication, planning, modeling, construction, deployment) plus umbrella activities (project tracking, risk management, quality assurance, reviews, measurement, configuration management, reusability, work product preparation).
- **Myths** (management, customer, practitioner) that cause failures. Management: "we have standards, so it is covered", "add more people when late". Customer: "a general statement of objectives is enough", "software is flexible so change is easy". Practitioner: "once the program runs, we are done", "no quality until it runs", "the only deliverable is working code". Use it for: spotting the myth behind a plan.
- **Process models**: waterfall, incremental, evolutionary (prototyping, spiral), concurrent, unified process; plan-driven vs agile. Process activities: specification, development, validation, evolution. Coping with change: prototyping, incremental delivery. Process improvement: measure, analyze, change.

## Agile

- Manifesto: individuals and interactions over processes and tools; working software over comprehensive documentation; customer collaboration over contract negotiation; responding to change over following a plan.
- Agile project management: Scrum (product backlog, sprint backlog, sprint 2 to 4 weeks, daily standup, review, retrospective), XP (planning game, small releases, simple design, TDD, refactoring, pair programming, continuous integration, sustainable pace, on-site customer). Scaling agile: large teams need extra coordination.
- Agile limits: weak when there is no customer feedback loop, when the team is a single person without discipline (the ceremony is skipped), when architecture is neglected, and for safety-critical work. Use it for: a solo builder adopting a mini-Scrum (weekly sprint, written Done criteria, a weekly demo to someone else).
- Spike solution (XP): throwaway prototype to reduce one technical unknown.

## Requirements engineering

- Functional requirements (what the system does) vs non-functional (performance, reliability, security, usability, cost, constraints). Domain requirements.
- Process: feasibility study, elicitation and analysis (interviews, observation, scenarios, user stories, prototypes), specification (SRS), validation (reviews, prototyping, test-case generation), change management.
- Good requirements are verifiable, unambiguous, consistent, complete, traceable. A requirement without a test is a wish.
- Requirements change is normal; plan for it with a change-control path. Volatility is a top risk driver.
- Use it for: Gate G2. Write 3 acceptance tests per Must requirement.

## Requirements modeling

- Scenario-based: use-case diagram (actors, use cases, include/extend), activity diagram, swimlane diagram (who does what). Start with use cases to see the product from the user's side.
- Class-based: identify analysis classes (noun extraction, general classification: entities, boundaries, controllers), class diagram, CRC cards (class, responsibilities, collaborators), analysis packages.
- Behavioral: sequence diagrams (message order), state diagrams (states, events, transitions). Patterns for requirements; web and mobile app modeling.
- Use it for: when the end product is unclear, diagramming the single core use case and its sequence exposes missing pieces faster than writing prose. Time budget for a solo project: 2 to 4 hours, not days.

## Architecture and design

- Architectural design decisions: system structure, distribution, patterns, non-functional fit. Views: logical, process, development, physical (4+1 style). Patterns: layered, MVC, repository, client-server, pipe and filter, microservices; application architectures: transaction processing, language processing, data-intensive.
- Object-oriented design: abstraction, modularity, information hiding, coupling and cohesion; design patterns (Observer, Factory, Strategy, Facade and others) as reusable solutions.
- Implementation issues: reuse (buy before build, with the cost of integration and lock-in), configuration management, host-target development, open-source development and licensing.
- Use it for: Gate G3. Write each decision as: option chosen, alternative rejected, reason, what would make us revisit.

## Reviews and metrics

- Cost impact of software defects: the later a defect is found, the more it costs (often cited as roughly an order of magnitude per phase). Defect amplification: an early defect spawns multiple later defects. Defect removal efficiency indicates review and test quality.
- Review spectrum by formality: informal (desk check, walkthrough), formal technical review (roles: producer, review leader, reviewers, recorder; guidelines: limit to about 2 hours, review the product not the producer, take notes). Postmortem evaluation after a project.
- Review metrics: effort per review, errors found, error density, preparation rate.
- Product metrics: size, complexity (cyclomatic), design metrics, maintainability, defect density.
- Use it for: a solo builder substitutes a checklist review and one external reviewer; AI-generated code needs at least a read-through of anything involving auth, money, or data deletion.

## Testing

- Verification (building the product right) vs validation (building the right product). Strategy: unit, integration (top-down, bottom-up, regression, smoke), validation (alpha, beta, acceptance), system (recovery, security, stress, performance). Test early; the strategy follows a V shape.
- White-box testing: basis path testing with cyclomatic complexity V(G) = E - N + 2 (edges minus nodes plus 2) equals the number of independent paths; condition and loop testing. Black-box testing: equivalence partitioning, boundary value analysis, orthogonal arrays, graph-based testing.
- Object-oriented testing: class testing, inter-class testing, state-based tests, scenario-based tests from use cases.
- Web and mobile testing: content, interface, navigation, performance, compatibility, usability, security; mobile adds device, connectivity and battery issues.
- Debugging: reproduce, isolate, hypothesize, test, fix, regression test.
- Use it for: define the test set at G2 and use it as the definition of done. For AI features add an evaluation set with expected behavior and a pass threshold.

## Umbrella activities

**Software configuration management**: identify configuration items, baselines, version control, change control (request, evaluate, authorize, implement, audit), status reporting, repository.

**Risk management** (Pressman):
- Reactive vs proactive strategy. Risk = uncertainty plus loss.
- Categories: project, technical, business; known, predictable, unpredictable; business sub-risks: market, strategic, sales, management, budget.
- Identification: generic and product-specific risks; risk item checklist across product size, business impact, customer characteristics, process definition, development environment, technology, staff size and experience; a risk questionnaire ordered by importance (committed sponsors, enthusiastic users, understood requirements, involved customers, realistic expectations, stable scope).
- Projection: build a **risk table** with columns risk, category, probability, impact, RMMM; sort by probability and impact; cut-off line where management stops attending to lower risks. Impact values: 1 catastrophic, 2 critical, 3 marginal, 4 negligible. Assess impact by nature, scope, timing. Risk exposure RE = P x C.
- RMMM: mitigation (reduce probability or impact), monitoring (watch factors that signal the risk is becoming real), management (contingency). Example: high staff turnover, with mitigation (meet staff, improve conditions), monitoring (morale, relationships), management (cross-training, documentation, backups). The RMMM plan can be inside the project plan, with risk information sheets.
- Rule: risks that are unlikely but catastrophic still deserve a contingency note; risks likely but trivial can be accepted.

**Maintenance and reengineering**: maintenance types corrective, adaptive, perfective, preventive; software evolves under change (Lehman's laws: continuing change, increasing complexity); reengineering (inventory, restructuring, reverse engineering, forward engineering). Use it for: the maintenance tail of a shipped project; plan a fixed hours budget per month or declare it unsupported.
