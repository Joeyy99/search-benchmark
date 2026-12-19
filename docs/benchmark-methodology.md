# Benchmark Methodology

## Fairness rules

1. Both algorithms use the same datasets.
2. Both algorithms use the same targets (`Dataset.all_targets`).
3. Sequential search receives the original values; binary search receives the
   sorted copy of the same values.
4. Comparisons are counted with the convention in `algorithms.md`.

## Measurements

- Time is measured with `time.perf_counter_ns()` and stored as `elapsed_ns`.
- With only 10 elements one search takes a very small time, so a single
  measurement is noisy. The runner owner (Juan) decides and documents here how
  many repetitions are executed and which value is reported (for example the
  average or the minimum).
- The owner also documents whether the sorting time is reported separately
  from the search time. Recommended: report it separately.

## Result table

One row per algorithm, dataset and target, with the columns defined in
`reporting/results_table.py`. The final conclusion must be based on the table
and on the evidence stored in `docs/evidence/`.

## Evidence

Store screenshots or text output of the executed benchmark in
`docs/evidence/`.
