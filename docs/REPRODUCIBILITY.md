# Reproduction Guide

This guide separates lightweight validation from the GPU and simulator stages.

## 1. Validate the release

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev,figures]"
python -m pytest
```

## 2. Validate local records and regenerate figures

Record-level experimental files are not included in the public repository.
With author-local or independently collected records, supply explicit paths:

```bash
python scripts/validate_paper_csvs.py \
  --data /path/to/private/result-records
python scripts/plot_iteration_results.py \
  --data /path/to/private/iteration-results.csv \
  --output-dir outputs/iteration_figures
```

The command creates separate vector plots for task success, accepted rollout
ratio, and action smoothness. It does not merge unlike metrics into one figure.

## 3. Prepare demonstrations

1. Synchronize external RGB, wrist RGB, robot state, action, timestamp, task,
   and episode identifiers at 30 Hz.
2. Convert each episode to the GR00T-compatible LeRobot v2 layout.
3. Freeze train, validation, and test episode identifiers before augmentation.
4. Compute normalization statistics from the training split only.

The release does not publish raw laboratory video. The required data fields and
split boundary are documented in the manuscript appendix.

## 4. Train the initial policy

Clone the tagged GR00T N1.7 upstream separately. Install this repository in the
same environment and apply the hook described in
`integrations/gr00t_n1_7/README.md`. Resolve all parameters from
`configs/paper_reproduction.yaml` and record each run:

```bash
python scripts/record_run_manifest.py \
  --checkpoint /path/to/checkpoint \
  --source-tree /path/to/training/source \
  --started-at 2026-01-01T00:00:00Z \
  --finished-at 2026-01-01T03:00:00Z \
  --training-command "<resolved command>" \
  --output outputs/run_manifest.json
```

## 5. Build object-decoupled scene assets

1. Estimate multiview camera poses and assign consistent instance labels to the masks.
2. Train Gaussian identity features, extract the target group and complete the exposed background.
3. Normalize each object in a local reference frame.
4. For hinged objects, annotate the axis, center, and lower and upper limits.
5. Split the Gaussian PLY while retaining all 3DGS fields.
6. Export the Gaussian asset with 3DGRUT. Build a collision mesh from each part's filtered centers.
7. Assemble rigid and revolute-joint assets in Isaac Sim and verify units.

The PLY splitter is provided in `scripts/split_gaussian_asset.py`; the hinge
metadata contract is `examples/structured_scene/hinge_metadata.schema.json`.

## 6. Run screened virtual rollouts

Implement simulator-specific adapters for `run_closed_loop_expansion`. Pass the
selection made by the operator during virtual recording together with the
measurements for the candidate trajectory. Only selected samples meeting the
automatic checks are passed to the incremental trainer. The selection flag is
not a request for another human decision after the automatic checks.

For the reported experiment, candidates and retained samples were counted by
task, method, round and seed. Criterion-specific rates are diagnostics, not a
partition of the unretained candidates. Per-candidate logging by a new adapter
can support a future stage-by-stage or workload analysis; it does not reconstruct
such a history for the reported runs.

The policy returns an action chunk of length \(H\). The rollout adapter executes
the first eight actions, acquires a new observation, and requests a new action
chunk. This receding-horizon rule is repeated until success, failure, or the
episode timeout.

The implemented predicate covers collision proxies, workspace, joint limits,
target visibility, hinge limits, structural residuals, and action smoothness.
It does not establish contact-force, friction, or dynamic-stability validity.

## 7. Evaluate without cross-batch mixing

In Table 5, aggregate final-round counts by method over three tasks and five
seeds (20 trials per group). Report 95% Wilson intervals for the proportions
and sample standard deviations over the 15 group means for steps and smoothness.

In Table 6, group the complete policy's deployment trials by task and seed.
The four tasks have 12, 12, 8 and 10 trials per seed, respectively. Pooling
successes gives 178/210 (84.8%); giving the 20 group rates equal weight
yields 84.375% (84.4%). Both summaries use the same trials. Wilson intervals
apply to the task and pooled trial proportions. See [the data interface](DATA.md)
for the aggregation utility. The intensity scan is a separate evaluation.
