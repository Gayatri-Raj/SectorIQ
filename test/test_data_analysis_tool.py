
from tools.data_analysis import analyze_dataset


if __name__ == "__main__":

    result = analyze_dataset.invoke({
        "file_path": "data/sample/sample_ev_sales.csv"
    })

    print("\n===== SECTORIQ DATA ANALYSIS TOOL =====")
    print(result)
