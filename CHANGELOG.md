# Changelog

## [0.3.2] - 2026-12-05

### Added
- Install instructions for Claude, Codex, Cursor, Gemini CLI and the skills CLI, a .zip download, a project website and an FAQ.

## [0.3.1] - 2026-12-05

### Fixed
- Interview replies include a dated kill criterion and name their methods.
- Portfolio answers state an explicit work-in-progress limit.

### Known issues
- Short answers often exceed the 700-word cap by up to about 80 words.

## [0.3.0] - 2026-12-05

### Changed
- Reference files and source tags are organized by textbook; the README lists the books.
- Rewrote the skill description so it starts on its own more reliably.

## [0.2.0] - 2026-12-03

### Added
- Short brief as the default chat answer (about 600 words); the full brief only on request or as a document.
- Eval cases for a returning user with a full profile, an unattended run, and calculator correctness.
- Unit tests for `premortem_calc.py`, run in CI.

### Fixed
- Interview replies now open with a provisional verdict and the findings already clear, instead of questions only.
- Short brief has a fixed seven-section layout with word budgets, and the skill no longer writes files or memory unless asked.

### Known issues
- Only the weak cases were rerun after the final edits; evals are single-run and LLM-judged.

## [0.1.1] - 2026-12-03

### Changed
- Replaced the fixed five-question intake with a sufficiency loop: multi-round interview, per-gate checklist of must-know inputs, stopping rules, and a confidence line on every verdict.
- Briefs now carry exactly one verdict word.

## [0.1.0] - 2026-12-03

### Added
- Initial skill: personalization protocol, six-gate pre-mortem, brief template.
- Reference files for project management, software engineering and management frameworks, plus AI-builder risks.
- `premortem_calc.py` (PERT, Monte Carlo, CPM, COCOMO, risk ranking, capacity, earned value).
- Three eval cases with graders.

### Known issues, planned for 0.2.0
- Answers are 3 to 4 times longer than a plain answer; add a short mode and a length budget.
- Add eval cases for a returning user with a full stored profile and for calculator correctness.
