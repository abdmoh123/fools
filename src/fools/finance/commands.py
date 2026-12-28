"""Typer commands for finance related stuff."""

from decimal import Decimal
from typing import Annotated

import typer

from fools.finance.calculator import (
    calc_compound_result,
    calc_debt_monthly_payments,
    calc_debt_payoff_years,
    calc_investment_time,
    calc_monthly_target,
    deflate_value,
)
from fools.finance.plotter import plot_projection_line_graph
from fools.finance.utils import print_decimal_dp

app = typer.Typer()


@app.command()
def compound(
    initial_value: Annotated[float, typer.Argument()],
    percent_rate: Annotated[float, typer.Argument()],
    years: Annotated[float, typer.Argument()],
    monthly_contribution: Annotated[float, typer.Option()] = 0,
) -> None:
    """Compound interest calculator command.

    Args:
        initial_value: Starting value to compound from
        percent_rate: Yearly compounding interest/profit rate
        years: Number of years to compound
        monthly_contribution: Optional monthly contribution value, defaults to 0
    """
    print_decimal_dp(
        calc_compound_result(
            Decimal(initial_value),
            Decimal(percent_rate),
            Decimal(years),
            Decimal(monthly_contribution),
        )
    )


@app.command()
def monthly_target(
    desired_target: Annotated[float, typer.Argument()],
    percent_rate: Annotated[float, typer.Argument()],
    years: Annotated[float, typer.Argument()],
    initial_value: Annotated[float, typer.Option()] = 0,
) -> None:
    """Minimum monthly contributions target calculator command.

    Args:
        desired_target: Desired monetary goal to reach
        percent_rate: Yearly interest/profit rate
        years: Number of years to reach target
        initial_value: Optional starting value compounding from, defaults to 0
    """
    print_decimal_dp(
        calc_monthly_target(
            Decimal(desired_target),
            Decimal(percent_rate),
            Decimal(years),
            Decimal(initial_value),
        )
    )


@app.command()
def investment_time(
    desired_value: Annotated[float, typer.Argument()],
    percent_rate: Annotated[float, typer.Argument()],
    initial_value: Annotated[float, typer.Argument()],
    monthly_contribution: Annotated[float, typer.Option()] = 0,
) -> None:
    """Calculate how long to reach a desired target.

    Args:
        desired_value: Desired monetary goal to reach
        percent_rate: Yearly interest/profit rate
        initial_value: Starting value compounding from
        monthly_contribution: Optional monthly contributions, defaults to 0
    """
    print(
        calc_investment_time(
            Decimal(desired_value),
            Decimal(percent_rate),
            Decimal(initial_value),
            Decimal(monthly_contribution),
        )
    )


@app.command()
def deflate(
    value: Annotated[float, typer.Argument()],
    inflation_rate: Annotated[float, typer.Argument()],
    years: Annotated[float, typer.Argument()],
) -> None:
    """Deflates the current value of money to its past value.

    Args:
        value: Original current day value
        inflation_rate: The currency average yearly inflation rate
        years: Number of years to deflate the input value to
    """
    print_decimal_dp(
        deflate_value(Decimal(value), Decimal(inflation_rate), Decimal(years))
    )


@app.command()
def payoff_years(
    initial_debt: Annotated[float, typer.Argument()],
    interest_rate: Annotated[float, typer.Argument()],
    monthly_payment: Annotated[float, typer.Argument()],
) -> None:
    """Calculate how many years it will take to pay off a debt.

    There is a chance that the payoff years is infinite. This happens if the
    inital debt is high or interest rate is high, and the monthly payment is too
    low (debt would never be paid off).

    Args:
        initial_debt: The initial debt value
        interest_rate: The interest rate of the debt/loan
        monthly_payment: How much per month is being paid off
    """
    print_decimal_dp(
        calc_debt_payoff_years(
            Decimal(initial_debt),
            Decimal(interest_rate),
            Decimal(monthly_payment),
        )
    )


@app.command()
def payoff_monthly(
    initial_debt: Annotated[float, typer.Argument()],
    interest_rate: Annotated[float, typer.Argument()],
    years: Annotated[float, typer.Argument()],
) -> None:
    """Calculate monthly payment required to pay off debt.

    Args:
        initial_debt: The initial debt value
        interest_rate: The interest rate of the debt/loan
        years: Target number of years to pay off the debt/loan
    """
    print_decimal_dp(
        calc_debt_monthly_payments(
            Decimal(initial_debt), Decimal(interest_rate), Decimal(years)
        )
    )


@app.command()
def plot_investment(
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
        Decimal(percent_rate),
        Decimal(years),
        num_segments,
        Decimal(initial_value),
        Decimal(monthly_contribution),
    )
