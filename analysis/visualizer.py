import pandas as pd
import plotly.express as px

def create_line_chart(
        dataframe : pd.DataFrame,
        x_column : str,
        y_column : str,
        title : str = "Trend Analysis"
):
    """
    Create an interactive line chart.
    """
    fig = px.line(
        dataframe,
        x = x_column,
        y = y_column,
        title = title,
        markers = True
    )
    fig.update_layout(
        template = "plotly_white",
        xaxis_title = x_column,
        yaxis_title = y_column,
    )
    fig.update_xaxes(
    dtick=1,
    tickformat=".0f"
    )
    return fig

def create_bar_chart(
        dataframe: pd.DataFrame,
        x_column : str,
        y_column : str,
        title : str = "Comparative Analysis"
):
    """
    Create an interactive bar chart.
    """
    fig = px.bar(
        dataframe,
        x = x_column,
        y = y_column,
        title = title
    )
    fig.update_layout(
        template = "plotly_white",
        xaxis_title = x_column,
        yaxis_title = y_column
    )
    return fig

