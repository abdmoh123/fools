# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
# mypy: disable-error-code="import-untyped"

"""Tests for the plotter module."""

from decimal import Decimal
from unittest.mock import MagicMock, patch

import plotext as plt
from fools.plotting.plotter import plot_projection_line_graph


def test_plotext() -> None:
    """Smoke tests that the plotext dependency was installed correctly."""
    _ = plt.test()


def _fake_calc(
    _initial_value: Decimal,
    _percent_rate: Decimal,
    _years: Decimal,
    _monthly_contribution: Decimal | None = None,
) -> Decimal:
    return _years


@patch("fools.plotting.plotter._plot_line_graph", autospec=True)
@patch(
    "fools.plotting.plotter.calc_compound_result",
    side_effect=_fake_calc,
    autospec=True,
)
def test_plot_projection_line_graph(
    mock_calc: MagicMock, mock_plot_line: MagicMock
) -> None:
    """Tests the data processing when plotting the projection plots."""
    percent_rate = Decimal("0.1")
    years = Decimal("30")
    num_segments = 31
    initial_value = Decimal("1000")

    plot_projection_line_graph(percent_rate, years, num_segments, initial_value)

    expected = [Decimal(i) for i in range(num_segments)]
    print(expected)
    mock_plot_line.assert_called_once_with(
        y_data=expected, x_data=expected, title="Value projection"
    )

    for value in expected:
        mock_calc.assert_any_call(
            initial_value=initial_value,
            percent_rate=percent_rate,
            years=value,
            monthly_contribution=Decimal("0"),
        )
