"""Typer commands for datagen related stuff."""

import io
from decimal import Decimal
from pathlib import Path
from typing import Annotated

import typer

from fools.datagen.funcs import (
    create_csv,
    generate_projection_data,
    write_to_csv,
)

app = typer.Typer(no_args_is_help=True)


# 1 month in a fraction of a year
_min_years: float = 0.0833333333


@app.command(no_args_is_help=True)
def csv(
    percent_rate: Annotated[float, typer.Argument(ge=0.0)],
    years: Annotated[float, typer.Argument(ge=_min_years)],
    num_segments: Annotated[int, typer.Option(ge=2)] = 100,
    initial_value: Annotated[float, typer.Option(ge=0.0)] = 0.0,
    monthly_contribution: Annotated[float, typer.Option(ge=0.0)] = 0.0,
    file_path: Annotated[Path | None, typer.Option()] = None,
) -> None:
    """Generates projection data and writes to a CSV file."""
    dataset = generate_projection_data(
        Decimal(str(percent_rate)),
        Decimal(str(years)),
        num_segments,
        Decimal(str(initial_value)),
        Decimal(str(monthly_contribution)),
    )
    if file_path is not None:
        write_to_csv(dataset, file_path)
    else:
        buffer = io.StringIO()
        create_csv(dataset, buffer)
        out_txt = buffer.getvalue()
        typer.echo(out_txt, nl=False)
