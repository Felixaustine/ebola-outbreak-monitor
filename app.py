
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Ebola Outbreak Monitor",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: "Gill Sans", "Gill Sans MT", Calibri, "Trebuchet MS", sans-serif;
}

.stApp {
    background: #1f2a44;
}

[data-testid="stHeader"] {
    background: rgba(31, 42, 68, 0.96);
}

[data-testid="stSidebar"] {
    background: #182238;
    border-right: 1px solid #34415f;
}

[data-testid="stSidebar"] * {
    color: #f2efe8 !important;
}

.block-container {
    padding-top: 1.3rem;
    padding-bottom: 2rem;
    max-width: 1480px;
}

h1, h2, h3 {
    color: #f5f2ea !important;
    font-weight: 600;
}

p, label {
    color: #e5e2da;
}

.hero {
    padding: 24px 28px;
    border-radius: 12px;
    background: #f4f1ea;
    border: 1px solid #d6d2c9;
    border-left: 6px solid #648d8a;
    box-shadow: 0 7px 18px rgba(7, 12, 24, 0.22);
    margin-bottom: 22px;
}

.hero-title {
    color: #26343b;
    font-size: 32px;
    font-weight: 600;
}

.hero-text {
    color: #657176;
    font-size: 16px;
    margin-top: 7px;
}

.metric-card {
    min-height: 132px;
    padding: 18px;
    border-radius: 10px;
    background: #f6f3ed;
    border: 1px solid #d7d2c8;
    border-top: 4px solid #6b8f8a;
    box-shadow: 0 6px 16px rgba(7, 12, 24, 0.20);
    margin-bottom: 8px;
}

.metric-title {
    color: #687478;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #26343b;
    font-size: 30px;
    font-weight: 600;
    margin-top: 8px;
}

.metric-subtitle {
    color: #768185;
    font-size: 12px;
    margin-top: 7px;
}

.status-card {
    min-height: 172px;
    padding: 20px;
    border-radius: 10px;
    background: #f6f3ed;
    border: 1px solid #d7d2c8;
    box-shadow: 0 6px 16px rgba(7, 12, 24, 0.20);
}

.status-country {
    color: #26343b;
    font-size: 21px;
    font-weight: 600;
}

.status-number {
    color: #26343b;
    font-size: 27px;
    font-weight: 600;
    margin-top: 12px;
}

.status-description {
    color: #687478;
    font-size: 13px;
    margin-top: 8px;
    line-height: 1.4;
}

.status-pill-red,
.status-pill-orange,
.status-pill-green {
    display: inline-block;
    border-radius: 5px;
    padding: 4px 9px;
    font-size: 11px;
    font-weight: 600;
    margin-top: 8px;
}

.status-pill-red {
    color: #8c3f3f;
    background: #f5e5e3;
    border: 1px solid #e6c5c1;
}

.status-pill-orange {
    color: #91613f;
    background: #f5eadf;
    border: 1px solid #e6d0bd;
}

.status-pill-green {
    color: #3f7255;
    background: #e4efe7;
    border: 1px solid #c4dbc9;
}

.info-box {
    background: #e6ece9;
    border: 1px solid #c5d2cc;
    border-left: 5px solid #5e837d;
    border-radius: 8px;
    padding: 15px 17px;
    color: #35494a;
    margin: 12px 0 18px 0;
}

div[data-testid="stDataFrame"] {
    background: #f7f4ee;
    border: 1px solid #d4d0c7;
    border-radius: 9px;
    overflow: hidden;
}

div[data-testid="stRadio"] label,
div[data-testid="stMultiSelect"] label,
div[data-testid="stSelectbox"] label {
    color: #f2efe8 !important;
}

small,
.stCaption {
    color: #d5d1c8 !important;
}

</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():

    reports = pd.read_csv(
        "ebola_reporting_checkpoints.csv",
        parse_dates=["report_date"]
    )

    admin = pd.read_csv(
        "ebola_admin_risk.csv",
        parse_dates=[
            "case_report_date",
            "indicator_date"
        ]
    )

    history = pd.read_csv(
        "historical_ebola_daily.csv",
        parse_dates=["date"]
    )

    metrics = pd.read_csv(
        "ebola_model_metrics.csv"
    )

    backtest = pd.read_csv(
        "ebola_model_backtest.csv",
        parse_dates=["date"]
    )

    importance = pd.read_csv(
        "ebola_feature_importance.csv"
    )

    return (
        reports,
        admin,
        history,
        metrics,
        backtest,
        importance
    )


reports, admin, history, metrics, backtest, importance = load_data()


def metric_card(title, value, subtitle):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def status_card(
    country,
    number,
    status,
    description,
    pill_class
):

    st.markdown(
        f"""
        <div class="status-card">
            <div class="status-country">{country}</div>
            <div class="{pill_class}">{status}</div>
            <div class="status-number">{number}</div>
            <div class="status-description">{description}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def style_chart(fig, height=430):

    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#f7f4ee",
        font=dict(
            family='"Gill Sans", "Gill Sans MT", Calibri, sans-serif',
            color="#35464a"
        ),
        margin=dict(
            l=20,
            r=20,
            t=35,
            b=20
        ),
        legend=dict(
            bgcolor="rgba(247,244,238,0.95)",
            bordercolor="#d5d0c7",
            borderwidth=1
        ),
        xaxis=dict(
            gridcolor="#e4e0d8",
            linecolor="#cfc9bf"
        ),
        yaxis=dict(
            gridcolor="#e4e0d8",
            linecolor="#cfc9bf"
        )
    )

    return fig


st.markdown(
    """
    <div class="hero">
        <div class="hero-title">Ebola Outbreak Monitor</div>
        <div class="hero-text">
            Reported cases, response activity, area risk
            and short-term forecast performance.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Sections",
    [
        "Current situation",
        "Area risk",
        "Past outbreaks",
        "Forecast review",
        "About the data"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    **Affected countries**

    - DRC
    - Uganda

    **Preparedness monitoring**

    - Kenya
    """
)

st.sidebar.caption(
    "Reported increases may include delayed laboratory confirmation."
)


if page == "Current situation":

    affected = [
        country for country in ["DRC", "Uganda"]
        if country in reports["country"].unique()
    ]

    selected = st.multiselect(
        "Affected countries",
        affected,
        default=affected
    )

    filtered = reports[
        reports["country"].isin(selected)
    ].copy()

    latest = (
        filtered.sort_values("report_date")
        .groupby("country")
        .tail(1)
    )

    total_cases = latest["confirmed_cases"].sum()
    total_deaths = latest["confirmed_deaths"].sum()

    cfr = (
        total_deaths / total_cases
        if total_cases > 0
        else 0
    )

    latest_date = filtered["report_date"].max()

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "Confirmed cases",
            f"{int(total_cases):,}",
            "DRC and Uganda"
        )

    with c2:
        metric_card(
            "Confirmed deaths",
            f"{int(total_deaths):,}",
            "Latest official reports"
        )

    with c3:
        metric_card(
            "Case fatality ratio",
            f"{cfr:.1%}",
            "Confirmed deaths ÷ cases"
        )

    with c4:
        metric_card(
            "Latest report",
            latest_date.strftime("%d %b"),
            latest_date.strftime("%Y")
        )

    st.markdown("### Regional status")

    latest_lookup = latest.set_index("country")

    drc_cases = (
        int(latest_lookup.loc["DRC", "confirmed_cases"])
        if "DRC" in latest_lookup.index
        else 0
    )

    uganda_cases = (
        int(latest_lookup.loc["Uganda", "confirmed_cases"])
        if "Uganda" in latest_lookup.index
        else 0
    )

    s1, s2, s3 = st.columns(3)

    with s1:

        status_card(
            "Democratic Republic of the Congo",
            f"{drc_cases:,} confirmed cases",
            "Active outbreak",
            "Transmission has been reported across affected eastern provinces.",
            "status-pill-red"
        )

    with s2:

        status_card(
            "Uganda",
            f"{uganda_cases:,} confirmed cases",
            "Active outbreak",
            "Cases remain linked to travel from DRC and related infections.",
            "status-pill-orange"
        )

    with s3:

        status_card(
            "Kenya",
            "0 confirmed cases",
            "Preparedness",
            "Border screening, surveillance and response readiness remain active.",
            "status-pill-green"
        )

    st.caption(
        "Kenya is excluded from the affected-country totals."
    )

    left, right = st.columns(2)

    with left:

        st.markdown("### Confirmed case reports")

        fig = px.line(
            filtered,
            x="report_date",
            y="confirmed_cases",
            color="country",
            markers=True,
            color_discrete_sequence=[
                "#567d88",
                "#b97858"
            ],
            labels={
                "report_date": "Report date",
                "confirmed_cases": "Confirmed cases",
                "country": ""
            }
        )

        fig.update_traces(
            line_shape="hv",
            line=dict(width=4),
            marker=dict(size=9)
        )

        fig.update_layout(
            hovermode="x unified"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:

        st.markdown("### Confirmed death reports")

        fig = px.line(
            filtered,
            x="report_date",
            y="confirmed_deaths",
            color="country",
            markers=True,
            color_discrete_sequence=[
                "#a75d5d",
                "#b4914d"
            ],
            labels={
                "report_date": "Report date",
                "confirmed_deaths": "Confirmed deaths",
                "country": ""
            }
        )

        fig.update_traces(
            line_shape="hv",
            line=dict(width=4),
            marker=dict(size=9)
        )

        fig.update_layout(
            hovermode="x unified"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    latest_table = latest[
        [
            "country",
            "report_date",
            "confirmed_cases",
            "confirmed_deaths",
            "recovered",
            "case_fatality_ratio",
            "source_name"
        ]
    ].copy()

    latest_table["case_fatality_ratio"] = (
        latest_table["case_fatality_ratio"] * 100
    ).round(1)

    latest_table = latest_table.rename(
        columns={
            "country": "Country",
            "report_date": "Report date",
            "confirmed_cases": "Confirmed cases",
            "confirmed_deaths": "Confirmed deaths",
            "recovered": "Recovered",
            "case_fatality_ratio": "CFR (%)",
            "source_name": "Source"
        }
    )

    st.markdown("### Latest country position")

    st.dataframe(
        latest_table,
        use_container_width=True,
        hide_index=True
    )


elif page == "Area risk":

    scored = admin[
        admin["risk_score"].notna()
    ].copy()

    highest = scored.sort_values(
        "risk_score",
        ascending=False
    ).iloc[0]

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "Highest-risk area",
            highest["admin_area"],
            "Operational composite score"
        )

    with c2:
        metric_card(
            "Risk score",
            f"{highest['risk_score']:.1f}",
            "Cases, spread and follow-up"
        )

    with c3:
        metric_card(
            "Contacts identified",
            f"{int(admin['contacts_identified'].sum()):,}",
            "Across monitored areas"
        )

    with c4:
        metric_card(
            "Areas monitored",
            f"{len(admin)}",
            "Provinces and districts"
        )

    map_data = admin.copy()
    map_data["map_score"] = (
        map_data["risk_score"].fillna(0)
    )

    fig = px.scatter_mapbox(
        map_data,
        lat="latitude",
        lon="longitude",
        size="confirmed_cases",
        color="map_score",
        color_continuous_scale=[
            "#6c9277",
            "#b68d4d",
            "#a65f5f"
        ],
        hover_name="admin_area",
        hover_data={
            "country": True,
            "confirmed_cases": True,
            "contacts_identified": True,
            "contact_followup_pct": True,
            "operational_risk_level": True,
            "latitude": False,
            "longitude": False,
            "map_score": False
        },
        zoom=4.2,
        height=540
    )

    fig.update_layout(
        mapbox_style="carto-positron",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(
            l=0,
            r=0,
            t=10,
            b=0
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    left, right = st.columns(2)

    with left:

        st.markdown("### Confirmed cases by area")

        fig = px.bar(
            admin.sort_values(
                "confirmed_cases",
                ascending=True
            ),
            x="confirmed_cases",
            y="admin_area",
            orientation="h",
            color="country",
            color_discrete_sequence=[
                "#567d88",
                "#b97858"
            ],
            labels={
                "confirmed_cases": "Confirmed cases",
                "admin_area": "",
                "country": ""
            }
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:

        st.markdown("### Contact follow-up")

        followup = admin.dropna(
            subset=["contact_followup_pct"]
        )

        fig = px.bar(
            followup.sort_values(
                "contact_followup_pct",
                ascending=True
            ),
            x="contact_followup_pct",
            y="admin_area",
            orientation="h",
            color="contact_followup_pct",
            color_continuous_scale=[
                "#a65f5f",
                "#b68d4d",
                "#6c9277"
            ],
            text="contact_followup_pct"
        )

        fig.update_traces(
            texttemplate="%{text:.1f}%",
            textposition="outside"
        )

        fig.update_xaxes(
            range=[0, 100]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    risk_table = admin[
        [
            "country",
            "admin_area",
            "confirmed_cases",
            "areas_affected",
            "contacts_identified",
            "contact_followup_pct",
            "risk_score",
            "operational_risk_level"
        ]
    ].copy()

    risk_table["risk_score"] = (
        risk_table["risk_score"].round(1)
    )

    risk_table = risk_table.rename(
        columns={
            "country": "Country",
            "admin_area": "Area",
            "confirmed_cases": "Cases",
            "areas_affected": "Affected areas",
            "contacts_identified": "Contacts",
            "contact_followup_pct": "Follow-up (%)",
            "risk_score": "Risk score",
            "operational_risk_level": "Risk level"
        }
    )

    st.dataframe(
        risk_table,
        use_container_width=True,
        hide_index=True
    )


elif page == "Past outbreaks":

    outbreak_sizes = (
        history.groupby("country")["cumulative_cases"]
        .max()
        .sort_values(ascending=False)
    )

    countries = outbreak_sizes.index.tolist()

    defaults = [
        country
        for country in [
            "Guinea",
            "Liberia",
            "Sierra Leone"
        ]
        if country in countries
    ]

    selected = st.multiselect(
        "Historical countries",
        countries,
        default=defaults
    )

    filtered = history[
        history["country"].isin(selected)
    ].copy()

    left, right = st.columns(2)

    with left:

        st.markdown("### Cumulative cases")

        fig = px.line(
            filtered,
            x="day_of_outbreak",
            y="cumulative_cases",
            color="country",
            color_discrete_sequence=[
                "#567d88",
                "#7b6f8e",
                "#b97858",
                "#6c9277",
                "#a65f5f"
            ]
        )

        fig.update_traces(
            line=dict(width=3)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:

        st.markdown("### Estimated daily cases")

        fig = px.line(
            filtered,
            x="day_of_outbreak",
            y="new_cases",
            color="country",
            color_discrete_sequence=[
                "#567d88",
                "#7b6f8e",
                "#b97858",
                "#6c9277",
                "#a65f5f"
            ]
        )

        fig.update_traces(
            line=dict(width=2.5)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    summary = (
        filtered.groupby("country")
        .agg(
            total_cases=("cumulative_cases", "max"),
            total_deaths=("cumulative_deaths", "max"),
            outbreak_days=("day_of_outbreak", "max")
        )
        .reset_index()
    )

    summary["case_fatality_ratio"] = (
        summary["total_deaths"] /
        summary["total_cases"] * 100
    ).round(1)

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )


elif page == "Forecast review":

    best = metrics.sort_values(
        "MAE"
    ).iloc[0]

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card(
            "Selected forecast",
            best["model"],
            "Best chronological performance"
        )

    with c2:
        metric_card(
            "Best MAE",
            f"{best['MAE']:.2f}",
            "Mean absolute error"
        )

    with c3:
        metric_card(
            "Best RMSE",
            f"{best['RMSE']:.2f}",
            "Root mean squared error"
        )

    metric_choice = st.radio(
        "Evaluation metric",
        ["MAE", "RMSE"],
        horizontal=True
    )

    fig = px.bar(
        metrics.sort_values(metric_choice),
        x="model",
        y=metric_choice,
        color="model",
        color_discrete_sequence=[
            "#6c9277",
            "#567d88",
            "#b97858",
            "#7b6f8e"
        ],
        text=metric_choice
    )

    fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )

    fig.update_layout(
        showlegend=False
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    selected_country = st.selectbox(
        "Backtest country",
        sorted(backtest["country"].unique())
    )

    country_test = backtest[
        backtest["country"] == selected_country
    ].copy()

    chart_data = country_test.melt(
        id_vars=["date"],
        value_vars=[
            "target_next_7_days",
            "baseline_prediction",
            "random_forest_prediction",
            "blended_prediction"
        ],
        var_name="series",
        value_name="cases"
    )

    chart_data["series"] = (
        chart_data["series"].replace({
            "target_next_7_days": "Actual next 7 days",
            "baseline_prediction": "Rolling baseline",
            "random_forest_prediction": "Random Forest",
            "blended_prediction": "Blended model"
        })
    )

    fig = px.line(
        chart_data,
        x="date",
        y="cases",
        color="series",
        color_discrete_sequence=[
            "#26343b",
            "#6c9277",
            "#567d88",
            "#7b6f8e"
        ]
    )

    fig.update_traces(
        line=dict(width=3)
    )

    fig.update_layout(
        hovermode="x unified"
    )

    st.plotly_chart(
        style_chart(fig, 480),
        use_container_width=True
    )

    left, right = st.columns(2)

    with left:

        st.markdown("### Model comparison")

        st.dataframe(
            metrics.sort_values("MAE"),
            use_container_width=True,
            hide_index=True
        )

    with right:

        st.markdown("### Feature importance")

        top_features = (
            importance.head(10)
            .sort_values(
                "importance",
                ascending=True
            )
        )

        fig = px.bar(
            top_features,
            x="importance",
            y="feature",
            orientation="h",
            color_discrete_sequence=[
                "#567d88"
            ]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


elif page == "About the data":

    regional_status = pd.DataFrame({
        "Country": [
            "DRC",
            "Uganda",
            "Kenya"
        ],
        "Classification": [
            "Affected",
            "Affected",
            "Preparedness"
        ],
        "Confirmed cases shown": [
            int(
                reports.loc[
                    reports["country"] == "DRC",
                    "confirmed_cases"
                ].max()
            ),
            int(
                reports.loc[
                    reports["country"] == "Uganda",
                    "confirmed_cases"
                ].max()
            ),
            0
        ],
        "Dashboard treatment": [
            "Included in outbreak totals",
            "Included in outbreak totals",
            "Excluded from outbreak totals"
        ]
    })

    st.markdown("### Regional classification")

    st.dataframe(
        regional_status,
        use_container_width=True,
        hide_index=True
    )

    sources = (
        reports[
            [
                "report_date",
                "country",
                "source_name",
                "source_url"
            ]
        ]
        .drop_duplicates()
        .sort_values(
            "report_date",
            ascending=False
        )
        .rename(
            columns={
                "report_date": "Report date",
                "country": "Country",
                "source_name": "Source",
                "source_url": "Source link"
            }
        )
    )

    st.markdown("### Reporting sources")

    st.dataframe(
        sources,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Source link":
            st.column_config.LinkColumn(
                "Source link"
            )
        }
    )

    st.markdown("### Modelling decision")

    st.markdown(
        """
        <div class="info-box">
            The seven-day rolling baseline was retained
            because it performed better than the more
            complex models during chronological testing.
        </div>
        """,
        unsafe_allow_html=True
    )

    limitations = pd.DataFrame({
        "Limitation": [
            "Sparse current outbreak data",
            "Changing case classifications",
            "Laboratory reporting delays",
            "Limited health-zone detail",
            "Interpolated historical data"
        ],
        "Effect": [
            "Restricts live model training",
            "Totals may be revised",
            "Reported growth may be overstated",
            "Geographic risk remains broad",
            "Daily incidence remains estimated"
        ]
    })

    st.markdown("### Main limitations")

    st.dataframe(
        limitations,
        use_container_width=True,
        hide_index=True
    )
