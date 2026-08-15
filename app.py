from pathlib import Path

import pandas as pd
import streamlit as st


# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="CIBC Rotation Impact Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"

LOGO_PATH = ASSETS_DIR / "cibc_logo.png"
BUILDING_PATH = ASSETS_DIR / "cibc_building.jpeg"
SIGN_PATH = ASSETS_DIR / "cibc_sign.jpeg"


# ============================================================
# SAFE GLOBAL STYLING
# ============================================================
st.markdown(
    """
    <style>
    .stApp {
        background-color: #ffffff;
    }

    .block-container {
        max-width: 1420px;
        padding-top: 0.75rem;
        padding-bottom: 1.4rem;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        background: rgba(255,255,255,0.94);
    }

    h1 {
        font-size: 3.1rem !important;
        line-height: 1.03 !important;
        font-weight: 800 !important;
        letter-spacing: -0.035em !important;
        color: #252b39 !important;
        margin-bottom: 0.75rem !important;
    }

    h2 {
        font-size: 2.05rem !important;
        line-height: 1.12 !important;
        font-weight: 800 !important;
        color: #252b39 !important;
        margin-top: 0.55rem !important;
        margin-bottom: 0.5rem !important;
    }

    h3 {
        font-size: 1.42rem !important;
        line-height: 1.18 !important;
        font-weight: 750 !important;
        color: #252b39 !important;
        margin-top: 0.4rem !important;
        margin-bottom: 0.35rem !important;
    }

    p, li, label {
        font-size: 1.04rem !important;
        line-height: 1.48 !important;
    }

    div[data-testid="stVerticalBlock"] {
        gap: 0.6rem;
    }

    div[data-testid="stHorizontalBlock"] {
        gap: 1.2rem;
    }

    div[data-testid="stMetric"] {
        border: 1px solid #e4e7ed;
        border-radius: 15px;
        padding: 0.95rem 1.05rem;
        background: #ffffff;
        min-height: 128px;
        box-shadow: 0 2px 8px rgba(20, 25, 35, 0.025);
    }

    div[data-testid="stMetric"] label {
        font-size: 1rem !important;
        font-weight: 650 !important;
        color: #252b39 !important;
    }

    div[data-testid="stMetricValue"] {
        font-size: 2.15rem !important;
        font-weight: 850 !important;
        color: #c8102e !important;
    }

    div[data-testid="stMetricDelta"] {
        font-size: 0.92rem !important;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        border-bottom: 1px solid #e2e5ea;
        margin-top: 0.2rem;
    }

    .stTabs [data-baseweb="tab"] {
        min-height: 58px;
        padding-left: 14px;
        padding-right: 14px;
        font-size: 1.02rem !important;
        font-weight: 650 !important;
        flex: 1 1 0;
        justify-content: center;
    }

    .stTabs [aria-selected="true"] {
        color: #c8102e !important;
        border-bottom: 4px solid #c8102e !important;
    }

    div[data-testid="stSlider"] label {
        font-size: 1.03rem !important;
        font-weight: 700 !important;
    }

    div[data-testid="stDataFrame"] {
        font-size: 1rem !important;
    }

    div[data-testid="stAlert"] p {
        font-size: 1.02rem !important;
    }

    hr {
        border: none;
        border-top: 1px solid #e5e7eb;
        margin: 1rem 0 !important;
    }

    /* Keep images visually subordinate to the content */
    div[data-testid="stImage"] {
        margin-top: 0.2rem;
        margin-bottom: 0.2rem;
    }

    @media (max-width: 900px) {
        h1 {
            font-size: 2.45rem !important;
        }

        h2 {
            font-size: 1.8rem !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HEADER
# ============================================================
brand_col, hero_col = st.columns([0.22, 0.78], gap="large")

with brand_col:
    if LOGO_PATH.exists():
        # Fixed width avoids the oversized transparent canvas creating excess whitespace.
        st.image(str(LOGO_PATH), width=205)
    else:
        st.markdown("## CIBC")

    st.markdown(
        """
        A 90-day framework for learning the business, identifying opportunities,
        delivering measurable impact, and translating results into recommendations
        for leadership.
        """
    )

with hero_col:
    st.markdown(
        "<p style='color:#c8102e;font-size:1.02rem;font-weight:800;"
        "letter-spacing:0.15em;margin:0 0 0.2rem 0;'>"
        "LEADERSHIP DEVELOPMENT PORTFOLIO</p>",
        unsafe_allow_html=True,
    )
    st.title("Rotation Impact Dashboard")

    k1, k2, k3, k4 = st.columns(4, gap="medium")

    with k1:
        st.metric(
            "Rotation Day",
            "47 / 90",
            "Diagnose & Prioritize",
            delta_color="off",
        )

    with k2:
        st.metric(
            "Stakeholders Engaged",
            "8",
            "Departments and Functions",
            delta_color="off",
        )

    with k3:
        st.metric(
            "Opportunities Identified",
            "5",
            "Potential Opportunities",
            delta_color="off",
        )

    with k4:
        st.metric(
            "Illustrative Value Identified",
            "$1.2M",
            "Financial Impact",
            delta_color="off",
        )


# ============================================================
# NAVIGATION
# ============================================================
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "01  My 90-Day Plan",
        "02  Rotation Scorecard",
        "03  Opportunity Prioritizer",
        "04  Executive Readout",
    ]
)


# ============================================================
# TAB 1 — 90-DAY PLAN
# ============================================================
with tab1:
    st.header("My 90-Day Plan")
    st.markdown(
        "Learn quickly, establish the right measures, identify the highest value "
        "opportunities, and leave the rotation with a clear path forward."
    )

    p1, p2, p3 = st.columns(3, gap="large")

    with p1:
        st.subheader("Days 1–30")
        st.markdown("### Learn & Understand")
        st.markdown(
            """
            **Questions I'm answering**
            - How does this business create value?
            - What does leadership care about?
            - Which KPIs actually drive performance?
            - Where are the largest friction points?

            **What I'm measuring**
            - Stakeholders engaged
            - Processes mapped
            - KPIs reviewed
            - Pain points identified

            **Deliverable:** Rotation Diagnostic
            """
        )

    with p2:
        st.subheader("Days 31–60")
        st.markdown("### Analyze & Prioritize")
        st.markdown(
            """
            **Questions I'm answering**
            - Where are the largest opportunities?
            - What is driving performance?
            - Which issues require leadership attention?
            - What has the highest potential impact?

            **What I'm measuring**
            - Opportunities identified
            - Estimated financial impact
            - Customer impact
            - Implementation complexity

            **Deliverable:** Opportunity Prioritization
            """
        )

    with p3:
        st.subheader("Days 61–90")
        st.markdown("### Deliver & Recommend")
        st.markdown(
            """
            **Questions I'm answering**
            - What can we actually implement?
            - Did the initiative improve performance?
            - What should leadership do next?
            - What should continue after my rotation?

            **What I'm measuring**
            - Initiatives launched
            - KPI improvement
            - Financial impact
            - Adoption and outstanding risks

            **Deliverable:** Executive Recommendation
            """
        )

    st.markdown("---")

    image_col, principle_col = st.columns([0.52, 0.48], gap="large")

    with image_col:
        if BUILDING_PATH.exists():
            # Use the building photo once only, and at a controlled size.
            st.image(str(BUILDING_PATH), width=500)

    with principle_col:
        st.markdown("### Rotation Principle")
        st.markdown("## Start with the business, not the dashboard.")
        st.markdown(
            """
            I would begin each rotation by understanding the customer, economics,
            operating model, leadership priorities, and decision cadence before
            defining the measures that matter most.
            """
        )
        st.markdown(
            """
            **The outcome:** a focused set of measures tied directly to business
            performance and leadership decisions.
            """
        )


# ============================================================
# TAB 2 — SCORECARD
# ============================================================
with tab2:
    st.header("Rotation Scorecard")
    st.markdown(
        "A leadership view of whether the rotation is creating measurable economic, "
        "customer, operational, strategic, and execution value."
    )

    s1, s2, s3, s4, s5 = st.columns(5, gap="medium")

    scorecards = [
        (s1, "Financial", "Revenue / cost savings / ROI", "Did we create economic value?"),
        (s2, "Customer", "NPS / adoption / retention", "Did the customer experience improve?"),
        (s3, "Operational", "Cycle time / productivity / errors", "Did the business become more effective?"),
        (s4, "Strategic", "Priority initiatives advanced", "Did we advance the strategy?"),
        (s5, "Execution", "Milestones delivered", "Did recommendations become action?"),
    ]

    for column, title, measure, question in scorecards:
        with column:
            st.subheader(title)
            st.markdown(f"**Primary measure**  \n{measure}")
            st.markdown(f"**Leadership question**  \n{question}")

    st.markdown("---")

    insight_col, measure_col = st.columns([0.5, 0.5], gap="large")

    with insight_col:
        st.markdown("### What success looks like")
        st.markdown(
            """
            Success is not measured by the number of analyses completed.
            It is measured by whether the work improves decision quality,
            advances a priority, and creates measurable value.
            """
        )

    with measure_col:
        st.markdown("### What I would report")
        st.markdown(
            """
            - Baseline versus current performance
            - Value created or protected
            - Customer and operational effect
            - Initiative status and risks
            - Recommended next leadership decision
            """
        )


# ============================================================
# TAB 3 — OPPORTUNITY PRIORITIZER
# ============================================================
with tab3:
    st.header("Opportunity Prioritizer")
    st.markdown(
        "Rank opportunities based on economic value, customer benefit, strategic "
        "alignment, and implementation effort."
    )

    c1, c2, c3, c4 = st.columns(4, gap="large")

    with c1:
        financial_weight = st.slider("Financial Impact", 1, 5, 5)

    with c2:
        customer_weight = st.slider("Customer Impact", 1, 5, 4)

    with c3:
        strategic_weight = st.slider("Strategic Alignment", 1, 5, 5)

    with c4:
        complexity_weight = st.slider("Implementation Complexity", 1, 5, 3)

    opportunities = pd.DataFrame(
        {
            "Opportunity": [
                "Digital Onboarding Improvement",
                "Process Automation",
                "Cross-Sell Initiative",
            ],
            "Financial Impact": [5, 3, 5],
            "Customer Impact": [5, 3, 3],
            "Strategic Alignment": [5, 4, 4],
            "Implementation Complexity": [3, 2, 5],
        }
    )

    opportunities["Priority Score"] = (
        opportunities["Financial Impact"] * financial_weight
        + opportunities["Customer Impact"] * customer_weight
        + opportunities["Strategic Alignment"] * strategic_weight
        - opportunities["Implementation Complexity"] * complexity_weight
    )

    ranked = opportunities.sort_values("Priority Score", ascending=False).reset_index(drop=True)
    top_priority = ranked.loc[0, "Opportunity"]

    st.success(f"Recommended Priority: {top_priority}")

    st.dataframe(
        ranked[
            [
                "Opportunity",
                "Financial Impact",
                "Customer Impact",
                "Strategic Alignment",
                "Implementation Complexity",
                "Priority Score",
            ]
        ],
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("---")

    decision_col, sign_col = st.columns([0.62, 0.38], gap="large")

    with decision_col:
        st.markdown("### Decision Discipline")
        st.markdown("## Prioritize what leadership can act on.")
        st.markdown(
            """
            The goal is not to produce the longest list of opportunities.
            It is to identify the few initiatives with the clearest value case,
            strongest strategic fit, and most realistic path to execution.
            """
        )

    with sign_col:
        if SIGN_PATH.exists():
            # Distinct second image, deliberately smaller than the building photo.
            st.image(str(SIGN_PATH), width=330)


# ============================================================
# TAB 4 — EXECUTIVE READOUT
# ============================================================
with tab4:
    st.header("Executive Readout — Day 90")
    st.markdown(
        "The final step is turning analysis into a decision that leadership can act on quickly."
    )

    e1, e2, e3, e4 = st.columns(4, gap="large")

    with e1:
        st.subheader("01")
        st.markdown("### What We Learned")
        st.markdown(
            """
            Digital onboarding represents the strongest illustrative opportunity
            to improve customer experience while reducing operational friction
            and cost to serve.
            """
        )

    with e2:
        st.subheader("02")
        st.markdown("### What the Data Suggests")
        st.markdown(
            """
            Improving completion rates and reducing processing time could increase
            customer conversion while lowering servicing requirements.
            """
        )

    with e3:
        st.subheader("03")
        st.markdown("### What I Recommend")
        st.markdown(
            """
            Launch a targeted onboarding improvement pilot, establish baseline KPIs,
            measure impact, and evaluate broader rollout based on results.
            """
        )

    with e4:
        st.subheader("04")
        st.markdown("### Decision Required")
        st.markdown(
            """
            - Proceed with pilot
            - Conduct additional analysis
            - Defer for now
            """
        )

    st.markdown("---")

    impact_col, next_col = st.columns([0.48, 0.52], gap="large")

    with impact_col:
        st.markdown("### Leadership Impact")
        st.markdown(
            """
            This framework ensures I learn quickly, focus on the highest value
            opportunities, deliver measurable impact, and leave a clear path
            forward for continued success.
            """
        )

    with next_col:
        st.markdown("### What I leave behind")
        st.markdown(
            """
            - A documented KPI baseline
            - A prioritized opportunity pipeline
            - A clear owner and next action for each initiative
            - A concise executive recommendation
            - A repeatable measurement approach for the next rotation
            """
        )


# ============================================================
# DISCLAIMER — BOTTOM OF PAGE
# ============================================================
st.markdown("---")
st.caption(
    "This independent portfolio project is created solely for demonstration purposes. "
    "It is not affiliated with, sponsored by, approved by, or endorsed by CIBC or CIBC Group. "
    "All metrics, scenarios, recommendations, and business examples shown are illustrative "
    "and do not represent actual CIBC data, results, or internal information."
)
