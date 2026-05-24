---
name: adversarial-paper-reviewer
description: Use when reviewing a research paper draft before submission (your own or a collaborator's), preparing a rebuttal, or judging whether a result is ready to claim — especially for a venue with a known top reject reason.
---

# Adversarial Paper Reviewer

## Overview
Find the strongest rejection case before a real reviewer does. A capable generalist
already audits statistics and structure well (CIs, contradictions, missing
motivation, undefined terms, de-anonymization). **It consistently misses a few
non-obvious, domain/venue/provenance categories.** This checklist forces those —
and forces running *all* categories every pass, because depth is otherwise
inconsistent (a generalist catches a different subset each time).

Tag every finding `[BLOCKER]` / `[MAJOR]` / `[MINOR]`, cite file:line, and write a
specific required action — flat declarations, never "consider...".

## Run ALL categories, every pass

**A. Statistical-claim audit.** Every number traces to a source. A comparative word
(improves / outperforms / significant) needs a paired CI whose bound excludes 0;
"significant" with a CI straddling 0 → `[BLOCKER]`; a point-estimate-only
comparison stated as a win → `[BLOCKER]`; numbers must agree across
abstract/table/text.

**B. Provenance / promotion gate — generalists miss this.** A headline must rest on
a *promoted / accepted / frozen* result, never a `candidate`, `vN-candidate`,
`_run/`, OOF / in-sample, or scratch artifact — **even if the number is correct.**
"candidate" in a source path is not a versioning nit; it means "not yet
review-cleared." Claim on an un-promoted result → `[BLOCKER]`.

**C. Resource-claim scoping — generalists miss this.** "No LLM / training-free /
no X" must be scoped to **test/inference time** and reconciled with the training
pipeline. Unscoped, or contradicted by training (e.g. LLM-paraphrased training
data) → `[MAJOR]`/`[BLOCKER]`.

**D. Venue reject-lever — generalists miss this (they don't know the venue's rule).**
Name the venue and its #1 reject reason, and check it explicitly. Robot-learning
venue (CoRL): concrete robot relevance, or a reviewer says "belongs at EMNLP/3DV"?
Absent → `[MAJOR]`.

**E. Paper-facing naming discipline — generalists treat as mere "clarity."**
Internal codenames / lineage / pool names must NOT appear in prose or **compiled
figures** (not just "define the acronym"). Internal name baked into a figure →
`[MAJOR]`; filesystem paths or dev version tags in prose → `[MAJOR]`.

**F. Over-claim scan.** grep SOTA / novel / first / outperforms / solves / proves —
each needs a CI-backed, named-baseline comparison, else `[MAJOR]`.

**G. Structure & clarity.** Intro motivation + prior-work gap + contributions;
method reproducible; terms defined; baselines external (not only self-comparison);
cost/accuracy trade-off framed; held-out vs selection split disclosed.

## Verdict
0 BLOCKER + 0 MAJOR → `accept` · any BLOCKER/MAJOR → `revise` · `reject` only if no
artifact in the project can support the core claim (needs new work, not edits).

## What backs categories A–C
Claim provenance is enforceable infrastructure, not vibes: a result registry
(scratch → candidate → accepted) plus a claim→artifact map. **REQUIRED REFERENCE:**
the claim-discipline workflow in the project's `paper_results/WORKFLOW.md`
(see `~/research-templates/paper_results/WORKFLOW.md`).
