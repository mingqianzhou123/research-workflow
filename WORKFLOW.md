# Research Workflow

A general, reusable workflow for ML/robotics research projects. Distilled from a
real CoRL submission post-mortem. Copy this into a new repo on day 1.

> **Core principle:** *Judge direction early, gate decisions, match process weight
> to certainty, freeze before writing.* The previous project was "run hard first,
> judge direction later." This flips it.

---

## The failure modes this prevents

Concrete anti-patterns observed in a real ~7-week project that ended as a
borderline MEDIUM submission:

1. **Infinite-variant method search.** 7–8 method names in 7 weeks, headline method
   decided the day before the deadline. Each step was "the last one wasn't good
   enough, try another version." No predefined stop.
2. **Anchoring a deadline to an immature direction.** Paper writing started while
   the method was still changing → abstract/figures rewritten 5+ times in 24h;
   a method figure still showed the *previous* method's names.
3. **Heavy process on an undecided direction.** A precise writer↔reviewer protocol
   amplified rework when the direction changed daily.
4. **No version control.** History reconstructed from file mtimes.
5. **A structural gap (e.g. multimodality) treated as an afterthought** instead of
   a day-1 red line — surfaced as the reviewer-obvious limitation only at week 6.
6. **Discovering "is this worth submitting?" at week 6** instead of week 2.

If any of these feels familiar mid-project, stop and re-read Phase 0–1.

---

## Phases and gates

Each phase ends in a **gate**: a written go/no-go you must pass before spending the
next phase's effort. Gates are cheap; skipping them is what costs weeks.

### Phase 0 — Frame (before a single line of method code)
Write the **one-page proposal** (template below). It must answer: the claim, the
novelty boundary vs the closest work, the strongest baseline, the success number,
and why this venue. Writing it forces out "we don't actually know what we're
proving" — which is the thing that otherwise hides until week 6.

- **GATE 0:** a one-sentence claim, a named strongest baseline, and a concrete
  go/no-go number all exist on paper. If you can't write them, you're not ready to
  code — keep framing.

### Phase 1 — Minimal viable method + strongest baseline (target: week 1–2)
Build the *simplest* version of the idea and the *strongest* baseline, and compare
honestly. The goal is a **promising / not-promising** signal, not a polished result.

- **GATE 1 (the most important gate):** Is the minimal method promising vs the best
  baseline, on the metric that matters? **Promising → Phase 2. Not → pivot or kill
  now.** This is the gate that, done at week 2, prevents the week-6 "is this worth
  it?" crisis. Be the harsh reviewer here, not at the deadline.

### Phase 2 — Method development (sprints with kill criteria)
Each idea is a **time-boxed sprint** with a predeclared kill rule. Before starting,
write three lines (template below): hypothesis / success threshold / time budget.
If it doesn't clear the threshold in the budget, **kill it — no "just one more
variant."** Log every sprint (including failures) as an experiment doc.

- **GATE 2:** the method is frozen. No more selector families, feature edits,
  prompt tuning, or "one more variant." Declare a hard freeze in writing.

### Phase 3 — Freeze and package
Promote the frozen results into an auditable trail: a result registry
(scratch → candidate → accepted), a claim→artifact map, paired CIs for every
comparative claim, and an explicit allowed/not-allowed claim boundary.

- **GATE 3:** every number that will appear in the paper traces to a frozen,
  registered artifact. No paper number without a source.

### Phase 4 — Write (only now)
Skeleton can exist earlier as placeholders, but **polish prose, figures, and claims
only after GATE 3.** Writing on un-frozen numbers is the single biggest source of
rework. Do a deliberate **adversarial self-review** (see reusable reviewer asset)
before submitting.

- **GATE 4 (submit / abort):** an honest reviewer pass says the strongest rejection
  case is survivable. If not, abort *this* deadline and strengthen — that decision
  is cheaper the earlier you make it.

---

## Always-on discipline (independent of phase)

- **`git init` on day 1.** One commit per experiment. History is not optional.
- **One experiment = one doc**, created when results land, with its predeclared
  go/no-go at the top. No silent results.
- **Result registry:** raw outputs are scratch; anything that feeds a claim is
  packaged (scratch → candidate → accepted), never overwritten in place.
- **Append-only journal:** dated entry every working session (Did / Learned / Next
  / Open questions). Never rewrite history.
- **ADR for every non-obvious choice** (encoder, fusion, abandoning a feature).
- **Claim discipline:** no quantitative claim without a cited source; comparative
  language ("improves", "matches") requires a paired CI whose bound excludes 0;
  never write a plausible-looking number — write `<TODO>` and a source path.
- **Figure standards:** result figures = matplotlib + a shared `plot_style.py`
  (serif ~8pt, exact column width, vector PDF, colorblind- and grayscale-safe);
  schematics = TikZ/Inkscape, **never AI image generation**. Clear+consistent, not fancy.
- **Process weight matches phase:** exploration = notebooks, fast/dirty, no heavy
  review machinery; consolidation = registry, claim audit, formal review. Don't
  bring deadline-phase rigor to an exploration-phase question.
- **Day-1 architecture red lines:** structural requirements (e.g. multimodality,
  real-robot relevance) go into the architecture from version 1 and into the GATE 1
  metric, not bolted on at the end.

---

## Templates

### Proposal one-pager (Phase 0)
```
1. Claim (one sentence): _______
2. Novelty boundary: closest prior work is ____; we differ by ____.
3. Strongest baseline we must beat / match: ____.
4. Success number (go/no-go): on metric ___ , ___ is "worth continuing";
   below ___ we pivot/kill.
5. Venue & why: ____ (what makes this in-scope, e.g. the robot-learning hook).
6. Known structural risks / red lines: ____ (e.g. needs multimodality from v1).
```

### Experiment doc header (every exp, Phase 1+)
```
# exp_NNN — <short title>
Hypothesis: ____
Predeclared success threshold: ____ (the number that means "win")
Kill criterion: ____ (what makes us stop, and the time budget, e.g. 3 days)
Config / data / seeds: ____
Result table (numbers cite a results/ path): ____
Verdict: win / kill / iterate-once  (and why)
```

### Sprint kill-criteria block (Phase 2, paste at sprint start)
```
SPRINT: <idea>
  hypothesis        : ____
  win if            : val metric >= ____
  budget            : ____ days
  kill if not met   : YES — no extra variants
```

### ADR (non-obvious decision)
```
# NNN — <decision>
Context: ____   Options: A ____ / B ____   Decision: ____   Why: ____
Consequences / what this forecloses: ____
```

---

## Red flags (say these out loud → stop and re-gate)

- "Let me just try one more variant." → GATE 2 exists for a reason; is this killing or iterating?
- "I'll start writing while the method settles." → No. Freeze first (GATE 3).
- "We'll add <the hard structural thing> at the end." → It's a day-1 red line or it's a reviewer's reject reason.
- "Is this even worth submitting?" appearing late. → That's a GATE 1 question; you skipped it.
- "The process is generating a lot of churn." → Direction is unstable; drop to exploration-weight process.
```
