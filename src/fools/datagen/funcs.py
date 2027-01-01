"""Functions for generating datasets for writing to csv files."""

from decimal import Decimal

from fools.calcs.interest import calc_compound_result
from fools.models.point2d import Point2D


def generate_projection_data(
    percent_rate: Decimal,
    years: Decimal,
    num_segments: int,
    initial_value: Decimal | None = None,
    monthly_contribution: Decimal | None = None,
) -> list[Point2D]:
    """Generates a list of investment projection data.

    The dataset includes both the value and the time the investment was at the
    given value at. The 2D point's X value represents the time, and the Y value
    represents the value at that time. The time is always in years (can be a
    percentage of a year).

    Args:
        percent_rate: The percent rate of the investment
        years: Number of years the money is invested for
        num_segments: How many X axis points to plot
        initial_value: The initial value of the investment, defaults to 0
        monthly_contribution: The monthly contribution to the investment,
            defaults to 0

    Returns:
        2D dataset of a projection of a given investment over time
    """
    initial_value = initial_value or Decimal("0")
    monthly_contribution = monthly_contribution or Decimal("0")

    x_width = years / (num_segments - 1)
    years_to_plot = [i * x_width for i in range(num_segments)]
    return [
        Point2D(
            year,
            calc_compound_result(
                initial_value,
                percent_rate,
                year,
                monthly_contribution,
            ),
        )
        for year in years_to_plot
    ]
