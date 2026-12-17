
import pandas as pd

from analysis.metrics import (
    calculate_growth_rate,
    calculate_cagr,
    calculate_market_share
)

from analysis.visualizer import (
    create_line_chart,
    create_bar_chart
)


# Sample dataset
data = pd.read_csv("data/sample/sample_ev_sales.csv")

# 1. Growth rate: Company A, 2022 to 2023
growth = calculate_growth_rate(1000, 1300)

# 2. CAGR: Company A, 2022 to 2025
cagr = calculate_cagr(1000, 2200, 3)

# 3. Market share: Company A, 2025
market_share = calculate_market_share(2200, 9000)

print("\n===== METRICS =====")
print("Growth rate:", growth, "%")
print("CAGR:", cagr, "%")
print("Market share:", market_share, "%")


# 4. Prepare data for visualizations
yearly_sales = (
    data.groupby("Year", as_index=False)["EV_Sales"]
    .sum()
)

company_sales = data[data["Year"] == 2025]

# 5. Generate charts
line_chart = create_line_chart(
    yearly_sales,
    "Year",
    "EV_Sales",
    "Annual EV Sales Trend"
)

bar_chart = create_bar_chart(
    company_sales,
    "Company",
    "EV_Sales",
    "Company EV Sales Comparison - 2025"
)

print("\n===== VISUALIZATION CHECK =====")
print("Line chart:", type(line_chart).__name__)
print("Bar chart:", type(bar_chart).__name__)
line_chart.show()
bar_chart.show()
