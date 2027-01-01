# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
# mypy: disable-error-code="import-untyped"

"""Terminal plotting functions."""

from collections.abc import Sequence
from decimal import Decimal

import plotext as plt

from fools.calcs.interest import calc_compound_result
from fools.models.numeric import RawNumeric
from fools.models.point2d import Point2D


def _plot_line_graph(
    y_data: Sequence[RawNumeric],
    x_data: Sequence[RawNumeric] | None = None,
    title: str = "",
    theme: str = "dark",
) -> None:
    if x_data is not None and len(y_data) != len(x_data):
        raise ValueError("X and Y data sequences have unequal length!")

    fig = plt.figure
    _ = fig.clear()

    _ = fig.theme(theme)
    if len(title.strip()) > 0:
        _ = fig.title(title)

    signal = (
        fig.signal(y_data).lines()
        if x_data is None
        else fig.signal(x_data, y_data).lines()
    )
    _ = fig.draw(signal)

    _ = fig.show()


def plot_projection_line_graph(
    percent_rate: Decimal,
    years: Decimal,
    num_segments: int,
    initial_value: Decimal | None = None,
    monthly_contribution: Decimal | None = None,
) -> None:
    """Plots a line graph projection of wealth that compounds.

    Args:
        percent_rate: The percent rate of the investment
        years: Number of years the money is invested for
        num_segments: How many X axis points to plot
        initial_value: The initial value of the investment, defaults to 0
        monthly_contribution: The monthly contribution to the investment,
            defaults to 0
    """
    initial_value = initial_value or Decimal("0")
    monthly_contribution = monthly_contribution or Decimal("0")

    x_width = years / (num_segments - 1)
    years_to_plot = [i * x_width for i in range(num_segments)]
    compounding_values = [
        calc_compound_result(
            initial_value,
            percent_rate,
            year,
            monthly_contribution,
        )
        for year in years_to_plot
    ]

    _plot_line_graph(
        y_data=compounding_values,
        x_data=years_to_plot,
        title="Value projection",
    )


def plot_2D_line_graph(
    data: Sequence[Point2D],
    title: str = "",
    theme: str = "dark",
) -> None:
    """Plots a given list of 2D points to a line graph.

    Args:
        data: A sequence of 2D data points
        title: The title of the figure/plot, empty by default
        theme: The theme of the plot, defaults to dark
    """
    # NOTE: Numeric values must be converted to the underlying value so plotext
    # can use it
    x_data: list[RawNumeric] = list(map(lambda p: p.x.value, data))
    y_data: list[RawNumeric] = list(map(lambda p: p.y.value, data))

    _plot_line_graph(x_data=x_data, y_data=y_data, title=title, theme=theme)
