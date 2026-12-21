import json
from langchain_core.tools import tool


@tool
def analyze_dataset(
    file_path: str,
    time_column: str = "",
    category_column: str = "",
    value_column: str = "",
    total_column: str = ""
) -> str:
    """Analyze an uploaded CSV or Excel dataset across any industry."""
    try:
        # Load pandas, Plotly and the analysis pipeline only when this tool
        # is actually used. Research-only requests should stay lightweight.
        from analysis.pipeline import run_analysis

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
        return json.dumps({"error": str(error)}, indent=2)
