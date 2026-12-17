import pandas as pd

def generate_analysis(dataframe : pd.DataFrame) -> dict:
    """
    Generate a structured quantitative summary of a dataset.
    """
    if dataframe.empty:
        raise ValueError("Can't analyze an empty dataset.")
    numeric_data = dataframe.select_dtypes(include = "number")
    summary = {
        "rows": len(dataframe),
        "columns": len(dataframe.columns),
        "column_names": dataframe.columns.to_list(),
        "missing_values": dataframe.isnull().sum().to_dict(),
        "duplicate_rows": int(dataframe.duplicated().sum()),
        "numeric_summary": (numeric_data.describe().round(2).to_dict())
    }
    return summary