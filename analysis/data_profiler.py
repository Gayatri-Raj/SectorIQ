import pandas as pd
from data_profiling import ProfileReport

def generate_profile(
        dataframe : pd.DataFrame,
        title : str = "SectorIQ Dataset Profile"
):
    """
    Generate an automated profile report for a dataset.
    """
    if dataframe.empty:
        raise ValueError("Can't profile an empty dataset")
    profile = ProfileReport(
        dataframe,
        title = title,
        explorative = True
    )
    return profile