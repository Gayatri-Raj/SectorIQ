
def calculate_growth_rate(
    previous_value: float,
    current_value: float
) -> float | None:
    """Calculate percentage growth between two values."""

    if previous_value == 0:
        return None

    return round(
        ((current_value - previous_value) / previous_value) * 100,
        2
    )


def calculate_cagr(
    beginning_value: float,
    ending_value: float,
    number_of_years: int
) -> float | None:
    """Calculate compound annual growth rate."""

    if beginning_value <= 0 or ending_value < 0 or number_of_years <= 0:
        return None

    return round(
        ((ending_value / beginning_value) ** (1 / number_of_years) - 1) * 100,
        2
    )


def calculate_market_share(
    entity_value: float,
    total_market_value: float
) -> float | None:
    """Calculate an entity's percentage of a total."""

    if total_market_value <= 0:
        return None

    return round(
        (entity_value / total_market_value) * 100,
        2
    )
