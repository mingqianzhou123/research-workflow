# research-workflow

A reusable research workflow, new-project scaffolding, and a paper-reviewer skill —
distilled from a real ML/robotics paper project (a post-mortem on what cost weeks).

## Contents

- **`WORKFLOW.md`** — the phase/gate research workflow. Core principle: *judge
  direction early, gate decisions, match process weight to certainty, freeze before
  writing.* Includes the anti-patterns it prevents and inline templates.
- **`research-templates/`** — day-1 scaffolding for a new project: a generalized
  `CLAUDE.md` rule set (experiment archival, result registry, journal, ADR,
  no-fabricated-numbers, API-key isolation), proposal / experiment / ADR / journal
  templates, a result registry + claim-discipline workflow, and a shared matplotlib
  `plot_style.py`. See `research-templates/README.md` for the `cp` + `git init` steps.
- **`skills/adversarial-paper-reviewer/`** — a Claude Code skill for pre-submission
  adversarial review. It targets the categories a capable generalist reviewer
  *misses*: provenance / promotion gate (claims must rest on promoted, not
  `candidate`, results), venue reject-lever (e.g. CoRL robot relevance),
  test-time resource scoping ("no LLM" → at test time), and paper-facing naming
  discipline (no internal codenames in prose/figures). Built test-first (the skill
  was written only after watching baseline reviewers miss exactly these).

## Use

1. Read `WORKFLOW.md` first.
2. New project: follow `research-templates/README.md` (copy templates, `git init`).
3. Reviewer skill: copy or symlink `skills/adversarial-paper-reviewer/` into
   `~/.claude/skills/` — Claude Code auto-discovers it for review/submission tasks.

> This repo is the shareable/versioned copy. The skill's *active* location is
> `~/.claude/skills/`; templates live at `~/research-templates/` for quick reuse.
