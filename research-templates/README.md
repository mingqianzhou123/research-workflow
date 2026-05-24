# research-templates

Reusable scaffolding for a new ML/robotics research project. Distilled from a real
CoRL project. Pairs with `~/WORKFLOW.md` (the phase/gate workflow).

## Day-1 init (the "research-project-init" steps)

```bash
NEW=~/path/to/new-project
mkdir -p "$NEW"/{docs/decisions,docs/experiments,results,paper_results/{candidates,accepted,superseded,registry}}
cd "$NEW" && git init                      # RULE 6: version control from commit 1

cp ~/WORKFLOW.md                              "$NEW"/WORKFLOW.md
cp ~/research-templates/CLAUDE.md.template    "$NEW"/.claude/CLAUDE.md   # then fill <PROJECT>/<VENUE>
cp ~/research-templates/PROPOSAL.template.md  "$NEW"/PROPOSAL.md         # GATE 0 — fill before any method code
cp ~/research-templates/JOURNAL.template.md   "$NEW"/JOURNAL.md
cp ~/research-templates/docs/decisions/ADR.template.md       "$NEW"/docs/decisions/000-template.md
cp ~/research-templates/docs/experiments/EXPERIMENT.template.md "$NEW"/docs/experiments/exp_000_template.md
cp ~/research-templates/paper_results/results_registry.csv   "$NEW"/paper_results/registry/results_registry.csv
cp ~/research-templates/paper_results/WORKFLOW.md            "$NEW"/paper_results/WORKFLOW.md
mkdir -p "$NEW"/plots && cp ~/research-templates/plots/plot_style.py "$NEW"/plots/plot_style.py
git -C "$NEW" add -A && git -C "$NEW" commit -m "scaffold: docs system + workflow"
```

## What each piece enforces (maps to WORKFLOW.md gates)

| File | Gate it serves |
|---|---|
| `PROPOSAL.md` | GATE 0 — claim / novelty / strongest baseline / go-no-go number / venue, before coding |
| `docs/experiments/exp_*` | every experiment archived with a predeclared kill criterion (GATE 1–2) |
| `paper_results/` registry + WORKFLOW | scratch → candidate → accepted; GATE 3 (no paper number without a registered source) |
| `.claude/CLAUDE.md` | always-on rules (archival, registry, journal, ADR, no-fabrication, API-key isolation) |
| `plots/plot_style.py` | shared figure style (result figures); schematics → TikZ, never AI image-gen |
| `JOURNAL.md` | append-only session log |

## Already-mature files to copy verbatim from the prior project
These were good as-is; reuse rather than rewrite:
- `docs/decisions/README.md` (ADR conventions)
- `paper_results/WORKFLOW.md` (candidate/accepted/superseded review workflow)
- If using a 2-agent writer↔reviewer setup: `paper/BRIDGE_PROTOCOL.md`
