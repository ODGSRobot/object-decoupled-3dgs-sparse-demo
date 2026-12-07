# Object-Decoupled 3DGS for Structure-Constrained Data Expansion

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776ab)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-Apache--2.0-0f766e)](LICENSE)
[![Paper](https://img.shields.io/badge/manuscript-Neurocomputing-8b5cf6)](docs/MANUSCRIPT_ALIGNMENT.md)

Paper-facing code, configuration, and project page for:

**Closed-Loop Data Expansion with Object-Decoupled 3D Gaussian Splatting for Rigid and Single-Hinge Object Manipulation**

Anonymous Authors

Under review

[Project page](https://odgsrobot.github.io/object-decoupled-3dgs-sparse-demo/) · [Reproduction guide](docs/REPRODUCIBILITY.md) ·
[Private-data interface](docs/DATA.md) · [Release checklist](docs/RELEASE_CHECKLIST.md) ·
[Hinge construction: walkthrough and video](docs/hinge-workflow.md) · [中文说明](README_zh-CN.md)

![Closed-loop framework](docs/assets/figures/fig01_framework_loop.svg)

## Overview

Sparse real demonstrations cover only a narrow part of the state-action space
needed for robust manipulation. This repository implements a closed-loop data
expansion framework with three components:

1. **Sparse-demonstration policy learning.** The released GR00T N1.7 model is
   fine-tuned with two training-only sequence regularizers. Model architecture,
   action sampling, and inference cost remain unchanged.
2. **Object-decoupled scenes.** Multiview instance labels supervise an identity
   feature for each Gaussian. After extracting an object, we complete the
   exposed background. Rigid poses and hinge angles control the edits.
3. **Screened virtual rollouts.** The current policy interacts with randomized
   virtual scenes. An operator selects task segments during recording. Selected
   segments enter incremental training only if they also meet the automatic checks.

## Reported Results

The release preserves the distinct denominators used by the manuscript:

| Evaluation batch | Result | Statistical unit |
|---|---:|---|
| Three-task method comparison | 259/300, 86.3% | Trial-weighted over five seeds |
| Sparse-only comparator | 226/300, 75.3% | Same three-task batch |
| Structure-free scene augmentation | 243/300, 81.0% | Same three-task comparison |
| Random augmentation | 221/300, 73.7% | Same three-task comparison |
| Four-task deployment of the complete policy | 178/210, 84.8% pooled; 84.4% equal-weight | Two summaries of the same 210 trials across 20 task-by-seed groups |
| Final virtual-rollout acceptance | 2390/2520, 94.8% | Three-task final iteration |
| Object-decoupled 3DGS | 27.68 dB PSNR, 0.895 SSIM, 0.110 LPIPS | Equal weight per scene; 9 scenes, 69 held-out views |

Table 6 covers pick-and-place, box/cabinet opening, microwave opening and
multistep retrieval. Table 5 compares methods on the three tasks other than
box/cabinet opening. Record-level experimental files are
not part of the public repository. The manuscript defines the evaluation
protocol and aggregation units; [docs/DATA.md](docs/DATA.md) describes the
private-data interface expected by the optional validation utilities.

## Repository Layout

```text
configs/                    Resolved paper and pipeline configuration
docs/                       GitHub Pages project site and reproduction notes
examples/structured_scene/  Hinge metadata schema
integrations/gr00t_n1_7/    Training-only regularization integration hook
scripts/                    Local validation, plotting, PLY splitting, and manifest utilities
src/odgs_sparse_demo/       Core reference implementation
tests/                      Unit tests for the public implementation
```

The core modules correspond directly to the method:

| Manuscript component | Implementation |
|---|---|
| Training-only loss terms | `regularization.py` |
| Rigid and hinge scene states | `scene.py` |
| Attribute-preserving Gaussian PLY split | `gaussian_ply.py` |
| Automatic checks and recording-time selection input | `feasibility.py` |
| Screened rollout and incremental update loop | `pipeline.py` |
| Metrics and confidence intervals | `metrics.py` |

## Quick Start

```bash
git clone <repository-url>
cd object-decoupled-3dgs-sparse-demo
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev,figures]"
python -m pytest
```

With independently collected or author-local records, validate a private result
directory and draw the three iteration figures as separate vector files:

```bash
python scripts/validate_paper_csvs.py --data /path/to/private/result-records
python scripts/plot_iteration_results.py \
  --data /path/to/private/iteration-results.csv \
  --output-dir outputs/iteration_figures
```

This writes separate task-success, rollout-acceptance, and action-smoothness
figures. Success and acceptance use Wilson intervals over count data; action
smoothness uses 95% t intervals over five seed means.

## Training Integration

Install policy dependencies only in the GR00T environment:

```bash
python -m pip install -e ".[policy]"
```

The integration hook composes

```text
L = L_flow + 0.05 L_temporal + 0.02 L_velocity
```

using the existing predicted vector field, noisy action trajectory, diffusion
time, and action mask. See
[integrations/gr00t_n1_7/README.md](integrations/gr00t_n1_7/README.md).

## Structured 3DGS Assets

The release assumes that multiview calibration, instance masks, and a trained
Gaussian PLY are available. The attribute-preserving split utility separates a
hinged asset while retaining opacity, scale, rotation, and spherical-harmonic
fields:

```bash
python scripts/split_gaussian_asset.py scene.ply \
  --output-dir outputs/medicine_box \
  --plane-point 0.0,0.0,0.0 \
  --plane-normal 0.0,1.0,0.0 \
  --hinge-center 0.0,0.0,0.0 \
  --hinge-axis 1.0,0.0,0.0
```

The numeric values above illustrate the command format and are not manuscript
measurements. Use calibrated object-specific values and record the generated
`hinge_split.json`. 3DGRUT export, collision-proxy generation, IsaacLab scene
assembly, and LeIsaac dataset conversion remain separate upstream stages; the
tested versions are pinned in [docs/UPSTREAMS.md](docs/UPSTREAMS.md).

## Screening Scope

The implemented predicate checks collision-proxy penetration, workspace and
joint limits, target visibility, hinge limits, structural residuals, and action
smoothness. The operator selects clips during virtual recording for inclusion in
the next training round, not solely for display. The grouped results give candidate
and retained counts and separate diagnostic rates, not an automatic decision
paired with a human decision for every candidate. Of 2,520 final-round candidates,
2,390 were retained; 130 were not. Neither number measures operator workload.
These checks do not validate contact force, friction, or dynamic stability.

## Release Boundary

This repository contains source code, resolved configuration, vector manuscript
figures, and compressed demonstration GIFs. It does not include record-level
robot trials, rollout logs, reconstruction measurements,
identifiable raw laboratory video, pretrained or fine-tuned model weights,
licensed upstream source trees, Word or LaTeX submission files, EndNote
libraries, PPT working files, or revision artifacts.

## Citation

```bibtex
@article{anonymous2026objectdecoupled3dgs,
  title   = {Closed-Loop Data Expansion with Object-Decoupled 3D Gaussian Splatting for Rigid and Single-Hinge Object Manipulation},
  author  = {Anonymous Authors},
  year    = {2026},
  note    = {Manuscript under review}
}
```

## License

Original code in this repository is released under the
[Apache License 2.0](LICENSE). Referenced upstream projects retain their own
licenses. Project-page acknowledgements are listed in
[docs/SITE_ATTRIBUTION.md](docs/SITE_ATTRIBUTION.md).
