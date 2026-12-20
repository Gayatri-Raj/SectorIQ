
from analysis.data_loader import load_dataset
from analysis.data_analyzer import generate_analysis as analyze_dataset
from analysis.metrics import (
    calculate_growth_rate,
    calculate_cagr,
    calculate_market_share
)
from analysis.visualizer import (
    create_line_chart,
    create_bar_chart
)


def run_analysis(
    file_path: str,
    time_column: str = None,
    category_column: str = None,
    value_column: str = None,
    total_column: str = None,
    include_profile: bool = True
) -> dict:
    """
    Run an industry-independent quantitative analysis pipeline.

    Column selections are optional. The pipeline performs
    general profiling and statistics regardless of schema.
    """

    dataframe = load_dataset(file_path)

    if include_profile:
        from analysis.data_profiler import generate_profile
        profile = generate_profile(dataframe)
    else:
        profile = None
    summary = analyze_dataset(dataframe)

    metrics = {}
    charts = {}

    # Validate user-selected columns.
    selected_columns = [
        time_column,
        category_column,
        value_column,
        total_column
    ]

    for column in selected_columns:
        if column and column not in dataframe.columns:
            raise ValueError(f"Column not found: {column}")

    # Time-series analysis.
    if time_column and value_column:
        if not dataframe[value_column].dtype.kind in "iuf":
            raise ValueError("Value column must be numeric.")

        trend_data = (
            dataframe.groupby(time_column, as_index=False)[value_column]
            .sum()
            .sort_values(time_column)
        )

        values = trend_data[value_column].tolist()

        if len(values) >= 2:
            metrics["growth_rate"] = calculate_growth_rate(
                values[-2],
                values[-1]
            )

            try:
                periods = (
                    trend_data[time_column].iloc[-1]
                    - trend_data[time_column].iloc[0]
                )

                number_of_periods = int(periods)
            except (TypeError, ValueError):
                number_of_periods = len(values) - 1

            if number_of_periods > 0:
                metrics["cagr"] = calculate_cagr(
                    values[0],
                    values[-1],
                    number_of_periods
                )

        charts["trend"] = create_line_chart(
            trend_data,
            time_column,
            value_column,
            f"{value_column} Trend"
        )

    # Category comparison.
    if category_column and value_column:
        comparison_data = (
            dataframe.groupby(category_column, as_index=False)[value_column]
            .sum()
            .sort_values(value_column, ascending=False)
        )

        charts["comparison"] = create_bar_chart(
            comparison_data,
            category_column,
            value_column,
            f"{value_column} by {category_column}"
        )

        if total_column:
            totals = (
                dataframe.groupby(category_column, as_index=False)[total_column]
                .first()
            )

            comparison_data = comparison_data.merge(
                totals,
                on=category_column,
                how="left"
            )

            comparison_data["market_share"] = comparison_data.apply(
                lambda row: calculate_market_share(
                    row[value_column],
                    row[total_column]
                ),
                axis=1
            )

            metrics["entity_shares"] = (
                comparison_data[
                    [category_column, "market_share"]
                ].to_dict("records")
            )

    return {
        "dataframe": dataframe,
        "profile": profile,
        "summary": summary,
        "metrics": metrics,
        "charts": charts
    }
