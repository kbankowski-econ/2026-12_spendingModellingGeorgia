"""
Georgia deck, cross-country slide: the distribution of 2023 spending-efficiency
gaps across all countries for investment, health and education, with Georgia
marked, so the calibration table that follows can be read against the range of
estimates rather than against the AE and EMDE medians alone.

Data: data/bcs_efficiency_scores_2023.csv, the 2023 rows of
output/efficiency-scores.csv in the replication package of Bańkowski, Cho and
Sher (2026), "Public Spending Efficiency" (github.com/gsher-econ/efficiency).
Scores are on a 0-1 scale; the gap plotted here is one minus the score, the
convention of the calibration table. Only the BCS scores are used.

One box per category. Boxes span the interquartile range with the median drawn
across; whiskers reach the most extreme country within 1.5 interquartile ranges,
and countries beyond that are drawn as points. Georgia is a diamond in the
category's colour with its name and gap printed beside it, so no legend is needed. Colours follow the deck:
blue for infrastructure, purple for the two human-capital categories.
"""
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

from deck_lines import (
    FIGURES_DIR, FONT_FAMILY, HUMAN_CAPITAL, INFRA, LABEL_BG, STYLE, PROJECT_ROOT,
)
from wp_charts import chart_display_cm, chart_render_px, font_px_for_pt, smart_save_image, write_pdf

INPUT_CSV = PROJECT_ROOT / "data" / "bcs_efficiency_scores_2023.csv"
STEM = "gapBoxesBCS"
COUNTRY = "GEO"
COUNTRY_LABEL = "Georgia"

CATEGORIES = [
    ("bcs_investment", "Infrastructure", INFRA),
    ("bcs_health", "Health", HUMAN_CAPITAL),
    ("bcs_education", "Education", HUMAN_CAPITAL),
]

DEFAULT_CM = (20.0, 10.0)
DEFAULT_DISPLAY_CM = (10.0, 5.0)
TARGET_FONT_PT = 7
OUTLIER_GREY = "#9E9E9E"


def load_gaps():
    df = pd.read_csv(INPUT_CSV)
    for col, _, _ in CATEGORIES:
        df[col] = 1 - df[col]
    return df


def render():
    df = load_gaps()
    width_px, height_px = chart_render_px(STEM, DEFAULT_CM)
    display_cm = chart_display_cm(STEM, DEFAULT_DISPLAY_CM)
    font_px = font_px_for_pt(TARGET_FONT_PT, width_px, display_cm[0])

    fig = go.Figure()
    country = df[df["iso3c"] == COUNTRY].iloc[0]
    labels = []
    for col, label, color in CATEGORIES:
        values = df[col].dropna()
        name = f"{label} (n={len(values)})"
        labels.append(name)
        fig.add_trace(go.Box(
            y=values, x=[name] * len(values), name=name,
            boxpoints="outliers", jitter=0.3, pointpos=0,
            marker=dict(color=OUTLIER_GREY, size=4, opacity=0.7),
            line=dict(color=color, width=STYLE["line_width"]),
            fillcolor="rgba(0,0,0,0)", whiskerwidth=0.4,
            showlegend=False, hoverinfo="skip",
        ))
        fig.add_trace(go.Scatter(
            x=[name], y=[country[col]], mode="markers", name=COUNTRY_LABEL,
            marker=dict(symbol="diamond", size=12, color=color,
                        line=dict(color="white", width=2)),
            showlegend=False, hoverinfo="skip",
        ))
        fig.add_annotation(
            x=name, y=country[col], text=f"{COUNTRY_LABEL} {country[col]:.3f}",
            showarrow=False, xanchor="left", xshift=14,
            font=dict(size=font_px, color="#212121"),
            bgcolor=LABEL_BG, borderpad=2,
        )

    fig.update_layout(
        template=STYLE["template"], width=width_px, height=height_px,
        margin=dict(t=15, b=50, l=40, r=25),
        font=dict(family=FONT_FAMILY, size=font_px),
        showlegend=False,
        boxgap=0.5,
    )
    axes = STYLE["axes"]
    fig.update_xaxes(
        categoryorder="array", categoryarray=labels, showgrid=False,
        linecolor=axes["linecolor"], linewidth=axes["linewidth"], ticks="",
        tickfont=dict(size=font_px), title=None,
    )
    fig.update_yaxes(
        range=[0, 0.56], dtick=0.1, tickformat=".1f",
        showgrid=axes["showgrid"], gridcolor=axes["gridcolor"], gridwidth=axes["gridwidth"],
        zeroline=False, linecolor=axes["linecolor"], linewidth=axes["linewidth"],
        ticks=axes["ticks"], tickfont=dict(size=font_px), title=None,
    )

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    smart_save_image(fig, FIGURES_DIR / f"{STEM}.png", display_cm)
    write_pdf(fig, FIGURES_DIR / f"{STEM}.pdf", width_px, display_cm[0])
    fig.write_html(FIGURES_DIR / f"{STEM}.html", auto_open=False)

    summary = df[["iso3c", "country", "income_group"] + [c for c, _, _ in CATEGORIES]]
    summary = summary.rename(columns={c: f"gap_{l.lower()}" for c, l, _ in CATEGORIES})
    summary.round(3).to_csv(FIGURES_DIR / f"{STEM}.csv", index=False)
    print(f"  Saved {STEM}.png, .pdf, .html and .csv")


if __name__ == "__main__":
    render()
