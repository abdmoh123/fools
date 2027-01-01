"""Typer commands for plotting related stuff."""

from decimal import Decimal
from typing import Annotated

import typer

from fools.plotting.plotter import plot_projection_line_graph

app = typer.Typer(no_args_is_help=True)


# 1 month in a fraction of a year
_min_years: float = 0.0833333333


@app.command(no_args_is_help=True)
def projection(
    percent_rate: Annotated[float, typer.Argument(ge=0.0)],
    years: Annotated[float, typer.Argument(ge=_min_years)],
    num_segments: Annotated[int, typer.Option(ge=2)] = 100,
    initial_value: Annotated[float, typer.Option(ge=0.0)] = 0.0,
    monthly_contribution: Annotated[float, typer.Option(ge=0.0)] = 0.0,
) -> None:
    """Plots a line graph showing an estimated investment projection.

    Args:
        percent_rate: The percent rate of the investment
        years: Number of years the money is invested for, must be at least
            0.0833 years (1 month)
        num_segments: Controls how detailed the plot will be, defaults to 100
        initial_value: The initial value of the investment, defaults to 0
        monthly_contribution: The monthly contribution to the investment,
            defaults to 0
    """
    plot_projection_line_graph(
        Decimal(str(percent_rate)),
        Decimal(str(years)),
        num_segments,
        Decimal(str(initial_value)),
        Decimal(str(monthly_contribution)),
    )
