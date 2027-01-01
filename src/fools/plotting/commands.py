"""Typer commands for plotting related stuff."""

import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Annotated

import typer

from fools.models.point2d import Point2D
from fools.plotting.plotter import (
    plot_2D_line_graph,
    plot_projection_line_graph,
)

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


@app.command()
def data(
    data_file: Annotated[typer.FileText, typer.Argument()] = "-",  # type: ignore[assignment]  # pyright: ignore[reportArgumentType]
    title: Annotated[str | None, typer.Option()] = None,
) -> None:
    """Reads and plots a csv file to a line chart.

    The CSV file must have 2 columns (one for time and another for investment
    value).

    Args:
        data_file: CSV file containing investment value history
        title: Title of the line chart, if left None, it will use the input file
            name, otherwise set it to "" if you want an empty title. If the file
            was passed through stdin, the title will be left empty by default
    """
    data_contents: list[Point2D] = []
    try:
        for row in csv.reader(data_file):
            try:
                # Ignore any column after the first 2
                time, value = (Decimal(str(cell)) for cell in row[:2])
            except ValueError, InvalidOperation:
                continue

            data_contents.append(Point2D(time, value))
    except Exception as e:
        typer.echo(f"Failed to parse csv file: {str(e)}", err=True)
        raise typer.Exit(1)

    # Can't get the file name from stdin, but we can if the path was passed as a
    # parameter. By default, the title will use the name of the file (excluding
    # the file extension) if no title was explicitly set. If the user wants an
    # empty title, they can pass the data by stdin, or explicitly set the title
    # option to "".
    title = title or (
        "" if str(data_file.name) == "<stdin>" else Path(data_file.name).stem
    )
    if len(data_contents) != 0:
        plot_2D_line_graph(data_contents, title=title)
    else:
        typer.echo("No data found in input csv file")
