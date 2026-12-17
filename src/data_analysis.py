
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_DIR / "data" / "emissions" / "emissions.csv"


def analyse_emissions():

    # Read dataset
    df = pd.read_csv(DATA_PATH)

    # Basic validation
    required_columns = [
        "year",
        "sector",
        "emissions_mtco2e"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    if df.isnull().any().any():
        raise ValueError("Dataset contains missing values.")

    if (df["emissions_mtco2e"] < 0).any():
        raise ValueError("Negative emissions values detected.")

    # Calculate total emissions by year
    totals = df.groupby("year")[
        "emissions_mtco2e"
    ].sum()

    # Find the highest-emitting sector in 2024
    latest_year = df["year"].max()

    latest_data = df[df["year"] == latest_year]

    highest_sector = latest_data.loc[
        latest_data["emissions_mtco2e"].idxmax()
    ]

    # Calculate change between first and last year
    first_year = df["year"].min()

    total_first = totals.loc[first_year]
    total_last = totals.loc[latest_year]

    percentage_change = (
        (total_last - total_first) / total_first
    ) * 100

    print("\nCLIMATE EMISSIONS ANALYSIS")
    print("-------------------------")

    print("\nTotal emissions by year:")
    print(totals)

    print("\nHighest-emitting sector:")
    print(highest_sector["sector"])

    print("\nEmissions in latest year:")
    print(highest_sector["emissions_mtco2e"], "MtCO2e")

    print("\nTotal percentage change:")
    print(round(percentage_change, 2), "%")


if __name__ == "__main__":
    analyse_emissions()
