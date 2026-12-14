# Productive Spending Policy Experiments: Georgia

Georgia case study, set up from the Türkiye case study
(`2025-05_spendingModellingTurkey`). It runs the same experiments on a Georgia
calibration (`GE_*` models) and builds a Georgia deck in `results/georgia/`,
next to the advanced-economy and EMDE benchmarks of Figure 13.

> **Status:** the Georgia efficiency gaps are calibrated (BCS 2026 for the main
> runs, Fiscal Monitor 2025 for the sensitivity runs). The steady-state targets
> are **provisional EMDE placeholders** until the country desk reports them. See
> [`calibration/georgia/parameters.md`](calibration/georgia/parameters.md).


This repository reproduces **Long-Term Gains in Output**, a six-panel
summary of productive public-spending policy experiments for advanced economies
and emerging market and developing economies.

The retained experiments cover:

- permanent reallocations of 1 percent of GDP from public consumption toward
  infrastructure, human capital, or R&D;
- gradual closure of infrastructure, human-capital, and R&D spending-efficiency
  gaps;
- EMDE efficiency reforms at two closure speeds, completing the gap narrowing by
  2050 or, faster, by 2040; and, at each speed, a sensitivity case whose initial
  gaps are exactly 10 percentage points above the calibrated gaps and are
  narrowed by the same amount;
- a 50/50 human-capital and R&D spending mix; and
- faster and slower private-sector technology diffusion.

The compiled result is
[`results/figure13/summary.pdf`](results/figure13/summary.pdf). No other
model experiments or analytical documents are included.

## Structure

```text
drivers/          Reduced MATLAB simulation and export drivers
models/           Shared Dynare model source and retained result files
scripts/          Five Python chart generators for the six panels
data/             Annual output responses used by the charts
results/          One folder per presentation
  figure13/       Figure 13 source, PDF, and panel outputs
  georgia/        Georgia case-study deck and its figures
calibration/
  georgia/        Georgia calibration inputs and open items
```

## Georgia

The Georgia calibration lives in three places:

- `models/GE_parameters.macro`: steady-state targets (provisional, EMDE values);
- `models/GEnorm_efficiency.macro`: BCS gaps, used in the main runs;
- `models/GElow_efficiency.macro` and `models/GEfm_efficiency.macro`: the
  +0.10 and Fiscal Monitor sensitivities.

To rerun only the Georgia experiments and rebuild the deck:

```bash
MODEL_FILTER=GE_ invoke models
invoke export presentation
```

## Requirements

- MATLAB R2024b
- Dynare 5.5
- IRIS Toolbox, commit `0a1bd29` ([kbankowski/IRIS-Toolbox](https://github.com/kbankowski/IRIS-Toolbox))
- Python 3.11 or later
- A LaTeX distribution with `latexmk` and `pdflatex`

Install the Python packages with:

```bash
python3 -m pip install -r requirements.txt
```

The default MATLAB paths match the local installation used to generate the
committed results. Set these environment variables when the toolboxes are
installed elsewhere:

```bash
export IRIS_PATH=/path/to/iris
export DYNARE_PATH=/path/to/dynare/matlab
```

## Reproduce Figure 13

To rebuild the dataset, charts, and results document from the committed model
outputs:

```bash
invoke rebuild
```

To solve all 21 experiments before rebuilding the figure:

```bash
invoke all
```

The stages can also be run separately:

```bash
invoke models
invoke export
invoke charts
invoke document
```

`MODEL_FILTER` can restrict a model run to names containing a substring. For
example, this runs only the higher-gap variants:

```bash
MODEL_FILTER=low invoke models
```
