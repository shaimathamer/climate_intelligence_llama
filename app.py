
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sys
from pathlib import Path

# Allow Python to find modules inside src
sys.path.append(str(Path(__file__).parent / "src"))

from llm import ask_climate_assistant

st.set_page_config(
    page_title="Climate Intelligence",
    layout="wide"
)

st.title("Climate Intelligence Assistant")
st.write("Climate reports, emissions analysis and mitigation scenarios.")

# Load emissions data
data_path = Path("data/emissions/emissions.csv")
df = pd.read_csv(data_path)

# Sidebar
st.sidebar.title("Navigation")

section = st.sidebar.radio(
    "Choose a section",
    [
        "Emissions Analysis",
        "Mitigation Scenario",
        "Climate Report Assistant"
    ]
)

# Section 1: Emissions
if section == "Emissions Analysis":

    st.header("Emissions Analysis")

    totals = df.groupby("year")["emissions_mtco2e"].sum()

    st.subheader("Total emissions by year")
    st.line_chart(totals)

    st.subheader("Emissions by sector")
    latest_year = df["year"].max()

    latest_data = df[df["year"] == latest_year]

    st.bar_chart(
        latest_data.set_index("sector")["emissions_mtco2e"]
    )

    st.metric(
        "Total emissions in latest year",
        f"{latest_data['emissions_mtco2e'].sum()} MtCO2e"
    )

# Section 2: Mitigation
elif section == "Mitigation Scenario":

    st.header("Mitigation Scenario")

    years = sorted(df["year"].unique())
    selected_year = st.selectbox("Select baseline year", years)

    baseline = df[df["year"] == selected_year].copy()

    sectors = baseline["sector"].tolist()
    selected_sector = st.selectbox("Select sector", sectors)

    reduction = st.slider(
        "Assumed emissions reduction (%)",
        min_value=0,
        max_value=100,
        value=20
    )

    original = baseline.loc[
        baseline["sector"] == selected_sector,
        "emissions_mtco2e"
    ].iloc[0]

    reduced = original * (1 - reduction / 100)

    baseline_total = baseline["emissions_mtco2e"].sum()
    new_total = baseline_total - original + reduced

    col1, col2, col3 = st.columns(3)

    col1.metric("Baseline emissions", f"{baseline_total:.2f} MtCO2e")
    col2.metric("Scenario emissions", f"{new_total:.2f} MtCO2e")
    col3.metric("Emissions avoided", f"{original - reduced:.2f} MtCO2e")

    st.subheader("Baseline vs mitigation")

    comparison = pd.DataFrame({
        "Emissions": [baseline_total, new_total]
    }, index=["Baseline", "Mitigation scenario"])

    st.bar_chart(comparison)

    st.info(
        "This is an illustrative scenario based on an assumed reduction. "
        "It is not a validated climate forecast."
    )

# Section 3: Climate report assistant
else:

    st.header("Climate Report Assistant")

    question = st.text_input(
        "Ask a question about your climate reports"
    )

    if st.button("Ask") and question:

        with st.spinner("Searching documents and generating an answer..."):

            answer = ask_climate_assistant(question)

        st.subheader("Answer")
        st.write(answer)
