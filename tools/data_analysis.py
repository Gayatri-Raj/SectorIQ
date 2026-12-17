
import json
from langchain_core.tools import tool
from analysis.pipeline import run_analysis


@tool
def analyze_dataset(
    file_path: str,
    time_column: str = "",
    category_column: str = "",
    value_column: str = "",
    total_column: str = ""
) -> str:
    """
    Analyze an uploaded CSV or Excel dataset across any industry.

    Optional column selections:
    - time_column: date or reporting period
    - category_column: company, region, country, product, etc.
    - value_column: revenue, sales, production, exports, etc.
    - total_column: relevant total for calculating entity shares

    Returns descriptive statistics, calculated metrics and
    dataset quality information.
    """

    try:
        result = run_analysis(
            file_path=file_path,
            time_column=time_column or None,
            category_column=category_column or None,
            value_column=value_column or None,
            total_column=total_column or None
        )

        output = {
            "dataset_summary": result["summary"],
            "calculated_metrics": result["metrics"],
            "available_charts": list(result["charts"].keys())
        }

        return json.dumps(output, indent=2, ensure_ascii=False)

    except Exception as error:
        return json.dumps({
            "error": str(error)
        }, indent=2)
