# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
# mypy: disable-error-code="import-untyped"

"""Tests for the plotter module."""

import plotext as plt


def test_plotext() -> None:
    """Smoke tests that the plotext dependency was installed correctly."""
    _ = plt.test()
