
from analysis.pipeline import run_analysis


if __name__ == "__main__":

    result = run_analysis(
        "data/sample/sample_ev_sales.csv"
    )

    print("\n===== DATASET SUMMARY =====")

    print(result["summary"])

    print("\n===== PROFILE GENERATED =====")

    print(type(result["profile"]).__name__)

    print("\n===== DATAFRAME PREVIEW =====")

    print(result["dataframe"].head())
