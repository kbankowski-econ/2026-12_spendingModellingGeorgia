# Impact of the desk steady-state targets (2026-12-14)

On 2026-12-14 the country desk proposed four Georgia steady-state targets,
which replaced the EMDE placeholders in `models/GE_parameters.macro`:

| Target | Before (EMDE) | After (desk) |
| --- | --- | --- |
| Annual trend output growth | 3.0 % | 5.5 % |
| Government consumption | 14.0 % of GDP | 13.0 % of GDP |
| Consumption tax | 15 % | 18 % |
| Public debt | 60 % of GDP | 35 % of GDP |

The infrastructure, human-capital and R&D spending shares and the labor-income
tax are still EMDE placeholders.

## Effect on Georgia output gains

Output response in percent, main runs (BCS efficiency gaps), before → after.
Before is commit `4939631` and after is commit `9ecff50`. The values are read
from `results/georgia/figures/figure{2,3,4}_*.csv`.

| Experiment | 2030 | 2050 |
| --- | --- | --- |
| Reallocation to infrastructure | 1.34 → 1.61 | 3.90 → 4.06 |
| Reallocation to human capital | 0.05 → 0.14 | 7.05 → 7.61 |
| Efficiency gains, infrastructure | 0.04 → 0.08 | 2.30 → 2.53 |
| Efficiency gains, human capital | 0.07 → 0.08 | 1.14 → 1.30 |
| Reallocation and efficiency combined, infrastructure | 1.39 → 1.68 | 6.20 → 6.59 |
| Reallocation and efficiency combined, human capital | 0.12 → 0.21 | 8.19 → 8.90 |

All gains are moderately larger, by about 4 to 14 percent by 2050, and the
experiments keep the same ranking. The advanced-economy and EMDE benchmark
series are unchanged. Which of the four targets drives the increase has not
been isolated.
