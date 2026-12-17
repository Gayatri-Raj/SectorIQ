
import pandas as pd
from pathlib import Path


def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Load a CSV or Excel dataset into a Pandas DataFrame.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    extension = path.suffix.lower()

    if extension == ".csv":
        dataframe = pd.read_csv(path)

    elif extension in [".xlsx", ".xls"]:
        dataframe = pd.read_excel(path)

    else:
        raise ValueError(
            "Unsupported file format. Use CSV or Excel."
        )

    if dataframe.empty:
        raise ValueError("The uploaded dataset is empty.")

    return dataframe
