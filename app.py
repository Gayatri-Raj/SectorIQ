import streamlit as st
import pandas as pd
import tempfile
import json
import re
import textwrap
import html

from pathlib import Path
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
)

from agent.research_agent import research


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SectorIQ | Intelligence Platform",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080f1d;
    --panel: #101b2d;
    --border: #26364d;
    --text: #edf3fb;
    --muted: #91a3bb;
    --accent: #5798f5;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: #0c1626;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

.block-container {
    padding-top: 2rem;
    max-width: 1450px;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--text) !important;
    font-weight: 700 !important;
}

p, label, span {
    color: var(--muted);
}

.brand {
    font-family: 'Manrope', sans-serif;
    font-size: 27px;
    font-weight: 800;
    color: #eaf2ff;
    letter-spacing: -1px;
}

.brand span {
    color: #5798f5;
}

.brand-caption {
    font-size: 11px;
    letter-spacing: 1.5px;
    color: #8195b1;
    text-transform: uppercase;
    margin-top: 3px;
}

.section-label {
    font-size: 11px;
    letter-spacing: 1.6px;
    font-weight: 700;
    color: #7891b2;
    text-transform: uppercase;
}

.hero {
    background: linear-gradient(120deg, #142743, #101b2d 70%);
    border: 1px solid #2b405e;
    border-radius: 14px;
    padding: 26px;
    margin: 15px 0 25px 0;
}

.hero h1 {
    font-size: 30px;
    margin-bottom: 7px;
}

.hero p {
    font-size: 14px;
    line-height: 1.7;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: #347fe5 !important;
    border: 1px solid #347fe5 !important;
    color: white !important;
    border-radius: 7px;
    font-weight: 600;
    min-height: 42px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #2568c5 !important;
    border-color: #2568c5 !important;
    color: white !important;
}

div[data-testid="stTextArea"] textarea,
div[data-testid="stTextInput"] input {
    background: #0c1728 !important;
    color: #edf3fb !important;
    border: 1px solid #30425c !important;
    border-radius: 8px;
}

div[data-testid="stTextArea"] textarea::placeholder,
div[data-testid="stTextInput"] input::placeholder {
    color: #8195b1 !important;
    opacity: 1;
}

[data-testid="stWidgetLabel"] p {
    color: #c4d2e5 !important;
}

[data-baseweb="select"] > div {
    background: #0c1728 !important;
    border-color: #30425c !important;
}

[data-baseweb="select"] * {
    color: #edf3fb !important;
}

div[data-testid="stFileUploader"] {
    background: #0c1728;
    border: 1px dashed #405674;
    border-radius: 9px;
    padding: 12px;
}

div[data-testid="stFileUploader"] * {
    color: #dce8f8 !important;
}

.stTabs [data-baseweb="tab"] {
    color: #9aacc4 !important;
}

.stTabs [data-baseweb="tab"][aria-selected="true"] {
    color: #5798f5 !important;
}

[data-testid="stMetricValue"] {
    color: #edf3fb !important;
}

[data-testid="stMetricLabel"] {
    color: #91a3bb !important;
}

hr {
    border-color: #26364d;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# PDF REPORT GENERATION
# ============================================================

def markdown_to_pdf(title, markdown_text):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=title,
        author="SectorIQ",
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "SectorIQTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=21,
        leading=26,
        textColor=colors.HexColor("#12356B"),
        alignment=TA_LEFT,
        spaceAfter=10,
    )

    heading_style = ParagraphStyle(
        "SectorIQHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=17,
        textColor=colors.HexColor("#174A91"),
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True,
    )

    subheading_style = ParagraphStyle(
        "SectorIQSubheading",
        parent=styles["Heading3"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#26364D"),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True,
    )

    body_style = ParagraphStyle(
        "SectorIQBody",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#26364D"),
        spaceAfter=6,
    )

    bullet_style = ParagraphStyle(
        "SectorIQBullet",
        parent=body_style,
        leftIndent=14,
        firstLineIndent=-8,
        spaceAfter=4,
    )

    story = [
        Paragraph(html.escape(title), title_style),
        Paragraph(
            "SectorIQ | Global Sector Intelligence",
            body_style
        ),
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#DCE5F1")
        ),
        Spacer(1, 10),
    ]

    for raw_line in (markdown_text or "").splitlines():

        line = raw_line.strip()

        if not line:
            story.append(Spacer(1, 4))
            continue

        if line.startswith("### "):
            content = html.escape(line[4:])
            story.append(Paragraph(content, subheading_style))

        elif line.startswith("## "):
            content = html.escape(line[3:])
            story.append(Paragraph(content, heading_style))

        elif line.startswith("# "):
            content = html.escape(line[2:])
            story.append(Paragraph(content, heading_style))

        elif line.startswith(("- ", "* ")):
            content = html.escape(line[2:])
            story.append(
                Paragraph("&#8226; " + content, bullet_style)
            )

        elif re.match(r"^\d+[.)]\s+", line):
            content = html.escape(line)
            story.append(Paragraph(content, bullet_style))

        else:
            content = html.escape(line)

            content = re.sub(
                r"\*\*(.*?)\*\*",
                r"<b>\1</b>",
                content
            )

            content = re.sub(
                r"\*(.*?)\*",
                r"<i>\1</i>",
                content
            )

            story.append(Paragraph(content, body_style))

    document.build(story)

    return buffer.getvalue()


# ============================================================
# SHARED HELPERS
# ============================================================

def render_page_header(title, subtitle):

    st.markdown(
        f'<div class="section-label">'
        f'SECTORIQ / {html.escape(title.upper())}'
        f'</div>',
        unsafe_allow_html=True
    )

    hero_html = textwrap.dedent(f"""
        <div class="hero">
            <h1>{html.escape(title)}</h1>
            <p>{html.escape(subtitle)}</p>
        </div>
    """)

    st.markdown(hero_html, unsafe_allow_html=True)


def save_uploaded_file(uploaded_file):

    suffix = Path(uploaded_file.name).suffix

    temporary_file = tempfile.NamedTemporaryFile(
        suffix=suffix,
        delete=False
    )

    temporary_file.write(uploaded_file.getbuffer())
    temporary_file.close()

    return Path(temporary_file.name)


# ============================================================
# SESSION STATE
# ============================================================

defaults = {
    "research_result": None,
    "research_query": "",
    "research_error": None,
    "quant_result": None,
    "quant_filename": None,
    "ingestion_results": [],
    "document_search_results": [],
    "document_search_query": "",
}

for key, default in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = default


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">Sector<span>IQ</span></div>
    <div class="brand-caption">Global Intelligence Platform</div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "Workspace",
        [
            "Research",
            "Quantitative Analysis"
        ],
        label_visibility="collapsed",
        key="navigation"
    )

    st.markdown("---")

    st.caption("AI-POWERED INDUSTRY INTELLIGENCE")
    st.caption("Research · Data · Documents")


# ============================================================
# RESEARCH WORKSPACE
# ============================================================

if page == "Research":

    render_page_header(
        "SectorIQ",
        "Research Workspace · Explore industries, markets and companies "
        "through AI-powered research and intelligence."
    )

    st.markdown("### What would you like to research?")

    with st.form("research_form"):

        research_query = st.text_area(
            "Research objective",
            value=st.session_state["research_query"],
            placeholder=(
                "Example: Analyse the global semiconductor industry "
                "in 2026, including market trends, growth drivers, "
                "competitive dynamics, challenges and future outlook."
            ),
            height=125,
            label_visibility="collapsed"
        )

        submitted = st.form_submit_button(
            "Research →",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if research_query.strip():

            try:

                with st.spinner(
                    "SectorIQ is researching your objective..."
                ):

                    result = research(research_query.strip())

                st.session_state["research_result"] = result
                st.session_state["research_query"] = research_query.strip()
                st.session_state["research_error"] = None

            except Exception as error:

                st.session_state["research_error"] = str(error)

        else:

            st.warning("Please enter a research objective.")

    if st.session_state.get("research_error"):

        st.error(
            f"Research failed: {st.session_state['research_error']}"
        )

    result = st.session_state.get("research_result")

    if result:

        st.markdown("---")
        st.markdown("### Research Findings")

        st.caption(
            f"Research objective: "
            f"{st.session_state['research_query']}"
        )

        report = result.get("report", "")

        st.markdown(report)

        if report:

            pdf_bytes = markdown_to_pdf(
                "SectorIQ Research Report",
                report
            )

            st.download_button(
                "Download Research Report (PDF)",
                data=pdf_bytes,
                file_name="SectorIQ_Research_Report.pdf",
                mime="application/pdf",
                key="download_research_pdf"
            )

        with st.expander("Research Execution Trace"):

            execution_trace = result.get("execution_trace", [])

            if execution_trace:

                for step in execution_trace:

                    step_type = step.get("type", "Execution")
                    tool_name = step.get("tool", "Unknown")

                    st.markdown(
                        f"**{step_type}:** `{tool_name}`"
                    )

                    arguments = step.get("arguments", {})

                    safe_arguments = {
                        key: value
                        for key, value in arguments.items()
                        if key != "file_path"
                    }

                    if safe_arguments:
                        st.json(safe_arguments)

            else:

                st.caption(
                    "No tools were invoked during this research run."
                )

    else:

        st.info(
            "Enter a research objective above to generate your "
            "first SectorIQ industry intelligence report."
        )


# ============================================================
# QUANTITATIVE ANALYSIS
# ============================================================

elif page == "Quantitative Analysis":

    render_page_header(
        "Quantitative Analysis",
        "Transform structured industry datasets into measurable "
        "business metrics, trends and analytical insights."
    )

    uploaded_file = st.file_uploader(
        "Upload a CSV or Excel dataset",
        type=["csv", "xlsx", "xls"],
        key="quant_dataset"
    )

    if uploaded_file:

        try:

            file_bytes = uploaded_file.getvalue()

            if uploaded_file.name.lower().endswith(".csv"):

                dataframe = pd.read_csv(BytesIO(file_bytes))

            else:

                dataframe = pd.read_excel(BytesIO(file_bytes))

            if dataframe.empty:

                st.error("The uploaded dataset is empty.")
                st.stop()

            st.success(
                f"Loaded {uploaded_file.name} successfully."
            )

            st.markdown("### Dataset Preview")

            st.caption(
                f"{dataframe.shape[0]} rows · "
                f"{dataframe.shape[1]} columns"
            )

            st.dataframe(
                dataframe.head(10),
                use_container_width=True
            )

            st.markdown("---")
            st.markdown("### Configure Analysis")

            all_columns = dataframe.columns.tolist()

            numeric_columns = dataframe.select_dtypes(
                include="number"
            ).columns.tolist()

            categorical_columns = [
                column
                for column in all_columns
                if column not in numeric_columns
            ]

            def default_index(options, preferred):

                if preferred in options:
                    return options.index(preferred)

                return 0

            time_options = ["None"] + all_columns
            category_options = ["None"] + categorical_columns
            value_options = ["None"] + numeric_columns

            time_column = st.selectbox(
                "Time / Reporting Period",
                time_options,
                index=default_index(time_options, "Year")
            )

            preferred_category = (
                "Company" if "Company" in all_columns
                else (
                    categorical_columns[0]
                    if categorical_columns else "None"
                )
            )

            category_column = st.selectbox(
                "Category / Company / Region",
                ["None"] + all_columns,
                index=default_index(
                    ["None"] + all_columns,
                    preferred_category
                )
            )

            preferred_value = (
                "EV_Sales_Units"
                if "EV_Sales_Units" in numeric_columns
                else (
                    numeric_columns[0]
                    if numeric_columns else "None"
                )
            )

            value_column = st.selectbox(
                "Numeric Value",
                value_options,
                index=default_index(
                    value_options,
                    preferred_value
                )
            )

            total_column = st.selectbox(
                "Total Market Value (Optional)",
                ["None"] + numeric_columns
            )

            run_quantitative_analysis = st.button(
                "Run Quantitative Analysis →",
                type="primary",
                use_container_width=True
            )

            if run_quantitative_analysis:

                if value_column == "None":

                    st.error("Select a numeric value column.")

                else:

                    temporary_path = None

                    try:

                        temporary_path = save_uploaded_file(
                            uploaded_file
                        )

                        from analysis.pipeline import run_analysis

                        with st.spinner(
                            "Profiling dataset and calculating metrics..."
                        ):

                            analysis_result = run_analysis(
                                file_path=str(temporary_path),
                                time_column=(
                                    None if time_column == "None"
                                    else time_column
                                ),
                                category_column=(
                                    None if category_column == "None"
                                    else category_column
                                ),
                                value_column=value_column,
                                total_column=(
                                    None if total_column == "None"
                                    else total_column
                                )
                            )

                        st.session_state["quant_result"] = analysis_result
                        st.session_state["quant_filename"] = uploaded_file.name

                    except Exception as error:

                        st.error(
                            f"Quantitative analysis failed: {error}"
                        )

                    finally:

                        if temporary_path and temporary_path.exists():
                            temporary_path.unlink()

            analysis_result = st.session_state.get("quant_result")

            if (
                analysis_result
                and st.session_state.get("quant_filename")
                == uploaded_file.name
            ):

                st.markdown("---")
                st.markdown("### Analysis Results")

                metrics = analysis_result.get("metrics", {})
                charts = analysis_result.get("charts", {})

                metric_columns = st.columns(3)

                growth_rate = metrics.get("growth_rate")
                cagr = metrics.get("cagr")

                with metric_columns[0]:

                    st.metric(
                        "Latest Growth Rate",
                        (
                            f"{growth_rate}%"
                            if growth_rate is not None else "N/A"
                        )
                    )

                with metric_columns[1]:

                    st.metric(
                        "CAGR",
                        (
                            f"{cagr}%"
                            if cagr is not None else "N/A"
                        )
                    )

                with metric_columns[2]:

                    st.metric(
                        "Dataset Records",
                        f"{len(dataframe):,}"
                    )

                st.markdown("### Key Analytical Insights")

                if time_column != "None":

                    trend = (
                        dataframe.groupby(time_column)[value_column]
                        .sum()
                        .sort_index()
                    )

                    if len(trend) >= 2:

                        first_value = trend.iloc[0]
                        last_value = trend.iloc[-1]

                        if first_value != 0:

                            change = (
                                (last_value - first_value)
                                / first_value
                            ) * 100

                            st.write(
                                f"• {value_column} changed by "
                                f"**{change:.2f}%** between "
                                f"{trend.index[0]} and {trend.index[-1]}."
                            )

                        else:

                            st.write(
                                "• The initial period has a zero value; "
                                "percentage change cannot be calculated."
                            )

                if category_column != "None":

                    category_totals = (
                        dataframe.groupby(category_column)[value_column]
                        .sum()
                        .sort_values(ascending=False)
                    )

                    if not category_totals.empty:

                        st.write(
                            f"• **{category_totals.index[0]}** has the "
                            f"highest total {value_column}: "
                            f"**{category_totals.iloc[0]:,.2f}**."
                        )

                        st.write(
                            f"• **{category_totals.index[-1]}** has the "
                            f"lowest total {value_column}: "
                            f"**{category_totals.iloc[-1]:,.2f}**."
                        )

                st.markdown("### Visual Analysis")

                if charts:

                    for chart_name, figure in charts.items():

                        st.plotly_chart(
                            figure,
                            use_container_width=True,
                            key=f"quant_{chart_name}"
                        )

                else:

                    st.info(
                        "No charts were generated. Select suitable "
                        "time or category columns."
                    )

                entity_shares = metrics.get("entity_shares")

                if entity_shares:

                    st.markdown("### Entity Market Shares")

                    st.dataframe(
                        pd.DataFrame(entity_shares),
                        use_container_width=True,
                        hide_index=True
                    )

                profile = analysis_result.get("profile")

                if profile is not None:

                    with st.expander("Dataset Quality & Detailed Profile"):

                        try:

                            st.components.v1.html(
                                profile.to_html(),
                                height=700,
                                scrolling=True
                            )

                        except Exception as error:

                            st.warning(
                                f"Could not display detailed profile: {error}"
                            )

                summary = analysis_result.get("summary")

                if summary:

                    with st.expander("Dataset Analysis Summary"):

                        if isinstance(summary, (dict, list)):
                            st.json(summary)

                        else:
                            st.write(summary)

        except Exception as error:

            st.error(
                f"Could not read the uploaded dataset: {error}"
            )

    else:

        st.info(
            "Upload a CSV or Excel dataset to begin quantitative analysis."
        )


