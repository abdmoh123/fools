"""Functions for generating datasets for writing to csv files."""

import csv
from collections.abc import Sequence
from decimal import Decimal
from pathlib import Path
from typing import TextIO

from fools.calcs.interest import calc_compound_result
from fools.models.numeric import RawNumeric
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


def create_csv(data: Sequence[Point2D], source: TextIO) -> None:
    """Creates a csv format in the given source.

    The source could be a string buffer, a file, or stdout.

    Args:
        data: The dataset to write
        source: Where the data is written to (in csv format)
    """
    prepared_dataset: list[dict[str, RawNumeric]] = [
        {"time": p.x.value, "value": p.y.value} for p in data
    ]

    writer = csv.DictWriter(
        source, fieldnames=prepared_dataset[0].keys(), lineterminator="\n"
    )
    writer.writeheader()
    writer.writerows(prepared_dataset)


def write_to_csv(data: Sequence[Point2D], file_path: Path) -> None:
    """Writes a given 2D point dataset to a csv file.

    Args:
        data: The dataset to write
        file_path: The path where to write the file to

    Raises:
        ValueError: When the file path is unresolvable or if the given file path
            is not a csv
    """
    if file_path.suffix.lower() != ".csv":
        raise ValueError(f"File path: {file_path} is not a csv file")

    try:
        resolved_path = file_path.resolve()
    except (OSError, RuntimeError) as e:
        raise ValueError(f"Unresolvable path: {file_path}") from e

    with open(resolved_path, "w", newline="", encoding="utf-8") as f:
        create_csv(data, f)
