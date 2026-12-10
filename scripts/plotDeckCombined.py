"""
Georgia deck, combined slide: output gains from a reallocation of expenditure
together with a gradual closure of the corresponding spending-efficiency gap,
for advanced economies, EMDEs and Georgia.

Half of the corresponding gap is closed by 2050 in all three panels, the reform
judged more realistic than full closure. The reallocation-only paths these lines
build on are the deck's reallocation slide.
"""
from deck_lines import (
    INFRA, HUMAN_CAPITAL, RD, LABEL_BG_SENSITIVITY, Panel, Series, Slide, render_slide,
)

INFRA_LABEL = "Infrastructure"
HC_LABEL = "Human capital"
RD_LABEL = "R&D"

SLIDE = Slide(
    panels=[
        # Only the advanced-economy set has an R&D experiment, and only there
        # does the R&D efficiency gap feed technology creation.
        Panel("combinedAE_yd_lines", [
            Series(INFRA_LABEL, "Model_HumanCapital_epsi_igeff25yhalf___yd", INFRA),
            Series(HC_LABEL, "Model_HumanCapital_epsi_cgeeff25yhalf___yd", HUMAN_CAPITAL),
            Series(RD_LABEL, "Model_HumanCapital_epsi_cgrd_eff25yhalf___yd", RD),
        ], color_legend=[(INFRA_LABEL, INFRA), (HC_LABEL, HUMAN_CAPITAL), (RD_LABEL, RD)]),
        Panel("combinedEM_yd_lines", [
            Series(INFRA_LABEL, "EM_Model_HumanCapital_epsiigeff25yhalf___yd", INFRA),
            Series(HC_LABEL, "EM_Model_HumanCapital_epsicgeeff25yhalf___yd", HUMAN_CAPITAL),
        ]),
        Panel("combinedGE_yd_lines", [
            Series(INFRA_LABEL, "GE_Model_HumanCapital_epsiigeff25yhalf___yd", INFRA),
            Series(HC_LABEL, "GE_Model_HumanCapital_epsicgeeff25yhalf___yd", HUMAN_CAPITAL),
        ]),
        # Sensitivity: Georgia on the Fiscal Monitor gaps. Rendered here rather
        # than on its own so it shares the y-range with the main panels.
        Panel("combinedGEfm_yd_lines", [
            Series(INFRA_LABEL, "GE_Model_HumanCapital_epsiigeff25yhfm___yd", INFRA),
            Series(HC_LABEL, "GE_Model_HumanCapital_epsicgeeff25yhfm___yd", HUMAN_CAPITAL),
        ], label_bgcolor=LABEL_BG_SENSITIVITY),
    ],
    color_legend=[(INFRA_LABEL, INFRA), (HC_LABEL, HUMAN_CAPITAL)],
)


if __name__ == "__main__":
    render_slide(SLIDE)
