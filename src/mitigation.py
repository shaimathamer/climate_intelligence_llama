
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR / "data" / "emissions" / "emissions.csv"
)


def run_mitigation_scenario(
    target_sector="Energy",
    reduction_percentage=20
):

    # Load emissions data
    df = pd.read_csv(DATA_PATH)

    # Select the latest year
    latest_year = df["year"].max()

    baseline = df[df["year"] == latest_year].copy()

    # Calculate baseline emissions
    baseline_total = baseline["emissions_mtco2e"].sum()

    # Check that the selected sector exists
    sector_data = baseline[
        baseline["sector"] == target_sector
    ]

    if sector_data.empty:
        raise ValueError("Sector not found in dataset.")

    if not 0 <= reduction_percentage <= 100:
        raise ValueError("Reduction must be between 0 and 100.")

    # Calculate the reduction
    baseline_sector = sector_data[
        "emissions_mtco2e"
    ].iloc[0]

    reduction = (
        baseline_sector * reduction_percentage / 100
    )

    # Calculate new emissions
    scenario = baseline.copy()

    scenario.loc[
        scenario["sector"] == target_sector,
        "emissions_mtco2e"
    ] -= reduction

    scenario_total = scenario["emissions_mtco2e"].sum()

    total_reduction = baseline_total - scenario_total

    overall_reduction_percentage = (
        total_reduction / baseline_total
    ) * 100

    # Display results
    print("\nMITIGATION SCENARIO")
    print("-------------------")

    print("Baseline year:", latest_year)
    print("Target sector:", target_sector)
    print("Assumed sector reduction:", reduction_percentage, "%")

    print("\nBaseline emissions:")
    print(round(baseline_total, 2), "MtCO2e")

    print("\nScenario emissions:")
    print(round(scenario_total, 2), "MtCO2e")

    print("\nEmissions avoided:")
    print(round(total_reduction, 2), "MtCO2e")

    print("\nOverall reduction:")
    print(round(overall_reduction_percentage, 2), "%")

    print("\nSector comparison:")
    print(scenario[["sector", "emissions_mtco2e"]])


if __name__ == "__main__":

    run_mitigation_scenario(
        target_sector="Energy",
        reduction_percentage=20
    )
