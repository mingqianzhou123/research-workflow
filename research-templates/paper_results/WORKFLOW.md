# Paper Results Workflow

`results/` is scratch evidence. Anything that feeds a paper claim is packaged and
registered here: **scratch → candidate → accepted** (→ superseded if replaced).

## When an experiment finishes
1. Keep raw output in `results/`.
2. Create `paper_results/candidates/YYYYMMDD_<scope>_<method>_<split>_<desc>/` with:
   `metadata.md`, `source_pointer.txt`, `result.json` or `summary.csv`.
3. Add/update one row in `registry/results_registry.csv`.
4. If it replaces an accepted result, set `supersedes=<result_id>` and request review.

## Candidate → accepted (review criteria)
A candidate becomes `accepted` only if: source artifact exists; split/metric scope
clear; command recoverable; metrics match the JSON/CSV; no known leakage/protocol
bug; claim worded appropriately; better-than or necessary-alongside existing accepted.

## Updating accepted results (never overwrite)
1. Copy old package to `paper_results/superseded/`.
2. Mark old row `status=superseded`.
3. Add new accepted package; update `table_claims.md` if a table/claim changes.
4. Note the replacement in `JOURNAL.md` if it affects paper numbers.

## Claim discipline (the part reviewers attack)
- Every paper number cites a registered source (registry row / accepted package / CI file).
- A `candidate` (un-promoted) row must not be the basis of a headline claim.
- Comparative language ("improves/outperforms/matches") needs a paired CI whose
  bound excludes 0; "significantly" with a CI straddling 0 is a blocker.
- A comparison with no aligned per-query artifact is point-estimate-only — say so,
  don't imply significance.
- Maintain `registry/table_claims.md`: each claim → the rows/CIs that back it, plus
  an explicit **disallowed-claims** list.
