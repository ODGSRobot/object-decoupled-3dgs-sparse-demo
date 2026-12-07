# Private Data Interface

The public repository does not contain record-level robot trials, virtual
rollout logs, reconstruction measurements or structure-error records.
These files remain outside Git because they contain
laboratory-operation records and experiment-specific provenance.

The public validation and plotting utilities are retained as reusable code.
They operate only on a path supplied explicitly by the user:

```bash
python scripts/validate_paper_csvs.py --data /path/to/private/result-records
python scripts/validate_paper_csvs.py --deployment /path/to/real_robot_trials.csv
python scripts/plot_iteration_results.py \
  --data /path/to/private/iteration-results.csv \
  --output-dir outputs/iteration_figures
```

Directory mode validates the seven input schemas in
[`schemas.py`](../src/odgs_sparse_demo/schemas.py). Table 5 uses
`iteration_results_long.csv`; Table 6 uses `real_robot_trials.csv`.

Deployment mode takes one row per trial with `task`, `method`, `seed`,
`trial_id` and binary `success`. Select the four Table 1 labels from a
single complete-policy batch (`Ours` or `Complete framework`), keeping
all successes and failures. Use the English names in the configuration or
their recorded Chinese labels. The utility reports per-task counts, pooled
rates with Wilson intervals, and an equal-weight mean over task and seed.
Trial counts are read from the input; the manuscript uses five seeds.

For rollout adapters the legacy `manual_review_passed` flag carries the
operator's recording-time selection. The rollout predicate combines it with
the automatic checks. The historical totals measure joint retention.

The manuscript defines the reported metrics, denominators, aggregation units,
and statistical protocol. Public code can be tested without access to the
private records by running:

```bash
python -m pytest
```

Raw camera video, Gaussian point clouds, USDZ assets, checkpoints, and
record-level experimental files are not stored in this Git repository.
