# Georgia calibration inputs

Georgia follows the Türkiye case study (repository
`2025-05_spendingModellingTurkey`). The model runs on the EMDE structure with
country-specific steady-state targets and spending-efficiency gaps. Model-side
names refer to `models/GE_parameters.macro` and `models/GE*_efficiency.macro`.

## Table 2: steady-state targets (PARTIAL)

**The country desk proposed four targets on 2026-12-14:** trend growth,
government consumption, the consumption tax and public debt. They are in
`models/GE_parameters.macro`, marked `desk`. The other four are still carried
over from the EMDE calibration and marked `TODO desk`. The effect of the four desk
targets on the results is recorded in
[`2026-12-14_desk-targets-impact.md`](2026-12-14_desk-targets-impact.md).

Targets in the format of Table 2 of the working paper (for Türkiye the desk
reported all eight):

| Reported target | Georgia | Model parameter | Conversion | EM value | Türkiye (for reference) |
| --- | --- | --- | --- | --- | --- |
| Annual trend output growth | **5.5 %** (`1.055^0.25`) | `g` (gross quarterly) | `(1+x)^0.25` | 1.0075 (3.03 %/yr) | 3.2 % |
| Government consumption | **13.0 %** | `Gcy` | share | 0.14 | 14.0 % |
| Infrastructure investment | _tbd_ | `Igiy` | share | 0.05 | 4.0 % |
| Human capital investment | _tbd_ | `Igey` | share | 0.02 | 3.0 % |
| Public R&D spending | _tbd_ | `Grdy` | share | 0.001 | 0.4 % |
| Consumption tax | **18 %** | `taucss` | rate | 0.15 | 15 % |
| Labor-income tax | _tbd_ | `tauwss` | rate | 0.10 | 28 % |
| Public debt level | **35 %** (`0.35*4`) | `byss` (quarterly GDP) | `x*4` | 2.4 (60 %) | 30 % |

After the macro is updated, rerun the Georgia experiments with
`MODEL_FILTER=GE_ invoke models`, then `invoke export presentation`. Also update
the Georgia column of the targets slide in `results/georgia/presentation.tex`.

## Table 4: spending efficiency gaps

Both sources are the ones used for Türkiye, read the same way: 2023 values,
with gap = 1 − efficiency score. The Türkiye numbers in the earlier project
reproduce exactly from these files, which confirms the reading.

- **Bankowski, Cho and Sher (2026), "BCS", used in the main runs:**
  `data/bcs_efficiency_scores_2023.csv`, row `GEO`.
- **Fiscal Monitor, October 2025, sensitivity:** `eff_gap` for `GEO`, 2023, in
  `2025-05_fmEfficiencyScores/docu/2025-08_resultsSharing/{INF,HLT,EDU,RND}_efficiency_gaps.csv`
  (model tag v23).

| Gap | **BCS 2026 (used)** | Fiscal Monitor 2025 | BCS score (raw) |
| --- | --- | --- | --- |
| Infrastructure | **0.260** | 0.476 | 0.740487 |
| Health | **0.215** | 0.281 | 0.784751 |
| Education | **0.293** | 0.403 | 0.707385 |
| R&D | n/a | n/a | n/a |

Mapped onto the model gap parameters. As for Türkiye, the single human-capital
gap is the simple average of health and education, taken from the rounded gaps:

| Model parameter | **BCS (used), `GEnorm`** | Fiscal Monitor, `GEfm` | +0.10 sensitivity, `GElow` | EMnorm | AE |
| --- | --- | --- | --- | --- | --- |
| `eGI_ss` (infrastructure) | **0.260** | 0.476 | 0.360 | 0.406 | 0.359 |
| `eGE_ss` (human capital) | **0.254** | 0.342 | 0.354 | 0.329 | 0.306 |
| `eGRD_ss` (R&D, in `GE_parameters.macro`) | 0.2 (EM value) | n/a | n/a | 0.2 | 0.399 |

Neither source has an R&D estimate for Georgia, so `eGRD_ss` keeps the EMDE
value. It does not affect the results: the R&D technology-creation channel is
inactive outside the AE calibration (`alphaRD=0`), and there is no Georgia R&D
experiment.

The two sources diverge more for Georgia than for Türkiye. On BCS, Georgia's
gaps are below the EMDE calibration, close to Türkiye's. On the Fiscal Monitor
estimates, the infrastructure gap (0.476) is above the EMDE value and the
education gap is large. The FM gaps have also been widening steadily since 2018
(infrastructure 0.390 to 0.476, education 0.349 to 0.403), so the choice of
year matters more than it did for Türkiye.
