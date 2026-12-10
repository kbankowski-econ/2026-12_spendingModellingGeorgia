"""
Georgia deck: one CSV per chart figure, combining the three panels that share a
slide. The panel renderer already writes the plotted data for each panel
separately (`<stem>.csv` in results/georgia/figures); this joins those files so
a figure's data can be handed over as a single table. Columns are
"<panel> | <series>", e.g. "Georgia | Infrastructure", one row per year.

Runs after the panel scripts, since it reads their output.
"""
from functools import reduce

import pandas as pd

from deck_lines import FIGURES_DIR

PANELS = [("AE", "Advanced economies"), ("EM", "EMDEs"), ("GE", "Georgia")]

# Output file stem -> panel-file prefix, in deck figure order.
FIGURES = {
    "figure2_reallocation": "reallocation",
    "figure3_efficiency": "efficiency",
    "figure4_combined": "combined",
}


def combine(prefix):
    frames = []
    for code, heading in PANELS:
        panel = pd.read_csv(FIGURES_DIR / f"{prefix}{code}_yd_lines.csv")
        panel = panel.rename(columns={c: f"{heading} | {c}" for c in panel.columns if c != "year"})
        frames.append(panel)
    return reduce(lambda left, right: left.merge(right, on="year", how="outer"), frames)


if __name__ == "__main__":
    for stem, prefix in FIGURES.items():
        combined = combine(prefix)
        path = FIGURES_DIR / f"{stem}.csv"
        combined.to_csv(path, index=False)
        print(f"  Wrote {path.name}: {len(combined)} rows, {len(combined.columns) - 1} series")
