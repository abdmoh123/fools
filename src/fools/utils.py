"""Miscellaneous utility functions."""

from decimal import Decimal


def print_decimal_dp(decimal: Decimal, decimal_places: int = 2) -> None:
    """Prints a given decimal at a given decimal place.

    Args:
        decimal: Decimal number to print
        decimal_places: Number of decimal places to format the number in,
            defaults to 2
    """
    print(f"{decimal:.{decimal_places}f}")


def print_decimal_sf(decimal: Decimal, significant_figures: int = 2) -> None:
    """Prints a given decimal at the given significant figure.

    Args:
        decimal: Decimal number to print
        significant_figures: Number of significant figures to format the number
            in, defaults to 2
    """
    print(f"{decimal:.{significant_figures}g}")
