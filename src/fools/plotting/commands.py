"""Typer commands for plotting related stuff."""

from decimal import Decimal
from typing import Annotated

import typer

from fools.plotting.plotter import plot_projection_line_graph

app = typer.Typer(no_args_is_help=True)


@app.command()
def projection(
    percent_rate: Annotated[float, typer.Argument()],
    years: Annotated[float, typer.Argument()],
    num_segments: Annotated[int, typer.Option()] = 100,
    initial_value: Annotated[float, typer.Option()] = 0,
    monthly_contribution: Annotated[float, typer.Option()] = 0,
) -> None:
    """Plots a line graph showing an estimated investment projection.

    Args:
        percent_rate: The percent rate of the investment
        years: Number of years the money is invested for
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
