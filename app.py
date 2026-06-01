"""
Robotization Maturity Assessment Tool
Streamlit front-end — single-page, multi-section wizard.
"""

import streamlit as st
from logic import build_summary, calculate_kf_scores, calculate_overall_score, determine_maturity_level
from charts import radar_chart, bar_chart, fig_to_bytes
from pdf_export import generate_pdf
from questions import KEY_FACTORS, MATURITY_LEVELS, RECOMMENDATIONS

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Robotization Maturity Tool",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    /* Dark background */
    .stApp { background-color: #0f1117; color: #f0f0f0; }

    /* Section headers */
    .kf-header {
        background: linear-gradient(90deg, #00b4d8 0%, #0077b6 100%);
        color: white;
        padding: 10px 18px;
        border-radius: 8px;
        font-size: 1.05rem;
        font-weight: 700;
        margin-bottom: 12px;
    }

    /* Maturity badge */
    .ml-badge {
        border-radius: 10px;
        padding: 18px 22px;
        text-align: center;
        font-size: 1.4rem;
        font-weight: 800;
        color: white;
        margin-bottom: 16px;
    }

    /* Score card */
    .score-card {
        background: #1a1d27;
        border: 1px solid #333355;
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 8px;
    }

    /* Info box */
    .info-box {
        background: #1a1d27;
        border-left: 4px solid #00b4d8;
        border-radius: 0 8px 8px 0;
        padding: 12px 16px;
        margin-bottom: 12px;
        font-size: 0.92rem;
        color: #cccccc;
    }

    /* Step box */
    .step-item {
        background: #1a1d27;
        border: 1px solid #333355;
        border-radius: 6px;
        padding: 10px 14px;
        margin-bottom: 6px;
        font-size: 0.9rem;
        color: #e0e0e0;
    }

    /* Radio label fix */
    div[data-testid="stRadio"] label { color: #d0d0d0 !important; font-size: 0.9rem; }

    /* Progress bar accent */
    .stProgress > div > div { background: #00b4d8; }

    /* Button */
    div.stButton > button {
        background: linear-gradient(90deg, #00b4d8, #0077b6);
        color: white;
        border: none;
        border-radius: 6px;
        font-weight: 700;
        padding: 0.5rem 1.5rem;
    }
    div.stButton > button:hover { opacity: 0.88; }
    </style>
    """,
    unsafe_allow_html=True,
)


# ── Session state init ────────────────────────────────────────────────────────
def _init_state():
    if "page" not in st.session_state:
        st.session_state.page = "intro"   # intro | questions | results
    if "answers" not in st.session_state:
        st.session_state.answers = {}
    if "company_info" not in st.session_state:
        st.session_state.company_info = {}


_init_state()


# ── Helper ────────────────────────────────────────────────────────────────────
def _ml_color(level: int) -> str:
    return MATURITY_LEVELS[level]["color"]


def _progress_pct() -> float:
    total = sum(len(kf["questions"]) for kf in KEY_FACTORS.values())
    answered = len(st.session_state.answers)
    return answered / total if total else 0


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 1: Introduction & Company Info
# ══════════════════════════════════════════════════════════════════════════════
def page_intro():
    col_logo, col_title = st.columns([1, 5])
    with col_logo:
        st.markdown("<div style='font-size:4rem;text-align:center;'>🤖</div>", unsafe_allow_html=True)
    with col_title:
        st.markdown(
            "<h1 style='color:#00b4d8;margin-bottom:0'>Robotization Maturity Tool</h1>"
            "<p style='color:#aaaaaa;margin-top:4px'>Based on Hetmanczyk (2024) — Digital Transformation in Production</p>",
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="info-box">
        This tool assesses your organisation's <strong>robotization maturity</strong> across
        seven key factors (KF1–KF7). Answer 21 questions to receive your maturity level
        (ML1–ML5), visual charts, and tailored improvement recommendations.
        <br><br>
        <strong>Reference:</strong> Hetmanczyk, M. (2024). <em>A Method to Evaluate the Maturity Level of
        Robotization of Production Processes in the Context of Digital Transformation.</em>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### Company Information")
    with st.form("company_form"):
        name = st.text_input("Company / Organisation Name", placeholder="e.g. Acme Manufacturing GmbH")
        sector = st.selectbox(
            "Industry Sector",
            [
                "Automotive",
                "Electronics & Semiconductors",
                "Food & Beverage",
                "Pharmaceuticals & Medical Devices",
                "Metal Fabrication & Machining",
                "Plastics & Rubber",
                "Logistics & Warehousing",
                "Aerospace & Defence",
                "Consumer Goods",
                "Other Manufacturing",
            ],
        )
        employees = st.selectbox(
            "Number of Employees",
            ["1–49 (Micro)", "50–249 (Small)", "250–999 (Medium)", "1 000–4 999 (Large)", "5 000+ (Enterprise)"],
        )

        submitted = st.form_submit_button("Start Assessment →", use_container_width=True)

    if submitted:
        if not name.strip():
            st.warning("Please enter your company name.")
        else:
            st.session_state.company_info = {
                "name": name.strip(),
                "sector": sector,
                "employees": employees,
            }
            st.session_state.page = "questions"
            st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 2: Questions
# ══════════════════════════════════════════════════════════════════════════════
def page_questions():
    st.markdown(
        f"<h2 style='color:#00b4d8'>Assessment Questions</h2>"
        f"<p style='color:#aaaaaa'>Company: <strong style='color:white'>{st.session_state.company_info['name']}</strong></p>",
        unsafe_allow_html=True,
    )

    pct = _progress_pct()
    st.progress(pct, text=f"Progress: {int(pct * 100)}% complete")

    with st.form("questions_form"):
        for kf_id, kf_data in KEY_FACTORS.items():
            st.markdown(
                f"<div class='kf-header'>{kf_id} — {kf_data['name']}</div>",
                unsafe_allow_html=True,
            )
            st.markdown(
                f"<div class='info-box'>{kf_data['description']}</div>",
                unsafe_allow_html=True,
            )

            for q in kf_data["questions"]:
                st.markdown(f"**{q['text']}**")
                option_labels = [f"**{score}** — {text}" for score, text in q["options"]]
                default_idx = 0
                if q["id"] in st.session_state.answers:
                    saved = st.session_state.answers[q["id"]]
                    default_idx = saved - 1

                choice = st.radio(
                    label=q["text"],
                    options=option_labels,
                    index=default_idx,
                    key=f"radio_{q['id']}",
                    label_visibility="collapsed",
                )
                # parse score from choice string
                st.session_state.answers[q["id"]] = int(choice.split("**")[1])
                st.markdown("<hr style='border:none;border-top:1px solid #333355;margin:10px 0'>", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

        col_back, col_submit = st.columns([1, 3])
        with col_back:
            back = st.form_submit_button("← Back")
        with col_submit:
            submit = st.form_submit_button("Calculate Maturity Level →", use_container_width=True)

    if back:
        st.session_state.page = "intro"
        st.rerun()

    if submit:
        total = sum(len(kf["questions"]) for kf in KEY_FACTORS.values())
        if len(st.session_state.answers) < total:
            st.warning("Please answer all questions before submitting.")
        else:
            st.session_state.page = "results"
            st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 3: Results
# ══════════════════════════════════════════════════════════════════════════════
def page_results():
    summary = build_summary(st.session_state.company_info, st.session_state.answers)
    level = summary["maturity_level"]
    ml_info = summary["maturity_info"]
    kf_scores = summary["kf_scores"]
    overall = summary["overall_score"]
    recs = summary["recommendations"]

    # Header
    st.markdown(
        f"<h2 style='color:#00b4d8'>Assessment Results</h2>"
        f"<p style='color:#aaaaaa'>Company: <strong style='color:white'>{summary['company_info']['name']}</strong> "
        f"| Sector: {summary['company_info']['sector']} | {summary['company_info']['employees']}</p>",
        unsafe_allow_html=True,
    )

    # Overall badge
    st.markdown(
        f"<div class='ml-badge' style='background:{ml_info['color']};'>"
        f"Overall Score: {overall:.2f} / 5.00 &nbsp;|&nbsp; {ml_info['label']}"
        f"</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<div class='info-box'>{ml_info['description']}</div>",
        unsafe_allow_html=True,
    )

    # Maturity scale legend
    cols = st.columns(5)
    for i, (lv, data) in enumerate(MATURITY_LEVELS.items()):
        with cols[i]:
            border = "3px solid white" if lv == level else "1px solid #444"
            st.markdown(
                f"<div style='background:{data['color']};border:{border};border-radius:8px;"
                f"padding:8px;text-align:center;color:white;font-size:0.78rem;font-weight:700;'>"
                f"{data['label']}<br><span style='font-weight:400;font-size:0.7rem;'>"
                f"{data['range'][0]:.1f}–{data['range'][1]:.1f}</span></div>",
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts side by side
    st.markdown("### Visual Results")
    c1, c2 = st.columns(2)
    with c1:
        radar_fig = radar_chart(kf_scores)
        st.pyplot(radar_fig, use_container_width=True)
    with c2:
        bar_fig = bar_chart(kf_scores)
        st.pyplot(bar_fig, use_container_width=True)

    # Per-KF score breakdown
    st.markdown("### Key Factor Breakdown")
    kf_cols = st.columns(2)
    for i, (kf_id, kf_data) in enumerate(KEY_FACTORS.items()):
        score = kf_scores[kf_id]
        lv = determine_maturity_level(score)
        lv_color = MATURITY_LEVELS[lv]["color"]
        with kf_cols[i % 2]:
            st.markdown(
                f"<div class='score-card'>"
                f"<span style='font-weight:700;color:#00b4d8'>{kf_id}</span> — {kf_data['name']}<br>"
                f"<span style='font-size:1.5rem;font-weight:800;color:{lv_color}'>{score:.2f}</span>"
                f"<span style='color:#aaaaaa;font-size:0.85rem'> / 5.00 &nbsp;|&nbsp; {MATURITY_LEVELS[lv]['label']}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )

    # Recommendations
    st.markdown(f"### Recommendations → {recs['next_level']}")
    st.markdown(
        f"<div class='info-box'>{recs['current_summary']}</div>",
        unsafe_allow_html=True,
    )
    for step in recs["steps"]:
        st.markdown(
            f"<div class='step-item'>▶ {step}</div>",
            unsafe_allow_html=True,
        )

    # PDF download
    st.markdown("### Download Report")
    pdf_bytes = generate_pdf(summary)
    st.download_button(
        label="⬇ Download PDF Report",
        data=pdf_bytes,
        file_name=f"robotization_maturity_{summary['company_info']['name'].replace(' ', '_')}.pdf",
        mime="application/pdf",
        use_container_width=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("← Start New Assessment"):
        st.session_state.page = "intro"
        st.session_state.answers = {}
        st.session_state.company_info = {}
        st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# Router
# ══════════════════════════════════════════════════════════════════════════════
def main():
    if st.session_state.page == "intro":
        page_intro()
    elif st.session_state.page == "questions":
        page_questions()
    elif st.session_state.page == "results":
        page_results()


if __name__ == "__main__":
    main()
