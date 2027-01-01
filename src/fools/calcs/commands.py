"""Typer commands for finance related stuff."""

from decimal import Decimal
from typing import Annotated

import typer

from fools.calcs.interest import (
    calc_compound_result,
    calc_debt_monthly_payments,
    calc_debt_payoff_years,
    calc_investment_time,
    calc_monthly_target,
    deflate_value,
)
from fools.utils import print_decimal_dp

app = typer.Typer(no_args_is_help=True)


@app.command(no_args_is_help=True)
def compounded_result(
    initial_value: Annotated[float, typer.Argument(ge=0.0)],
    percent_rate: Annotated[float, typer.Argument(ge=0.0)],
    years: Annotated[float, typer.Argument(ge=0.0)],
    monthly_contribution: Annotated[float, typer.Option(ge=0.0)] = 0.0,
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
            Decimal(str(initial_value)),
            Decimal(str(percent_rate)),
            Decimal(str(years)),
            Decimal(str(monthly_contribution)),
        )
    )


@app.command(no_args_is_help=True)
def monthly_target(
    desired_target: Annotated[float, typer.Argument(ge=0.0)],
    percent_rate: Annotated[float, typer.Argument(ge=0.0)],
    years: Annotated[float, typer.Argument(ge=0.0)],
    initial_value: Annotated[float, typer.Option(ge=0.0)] = 0.0,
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
            Decimal(str(desired_target)),
            Decimal(str(percent_rate)),
            Decimal(str(years)),
            Decimal(str(initial_value)),
        )
    )


@app.command(no_args_is_help=True)
def investment_time(
    desired_value: Annotated[float, typer.Argument(ge=0.0)],
    percent_rate: Annotated[float, typer.Argument(ge=0.0)],
    initial_value: Annotated[float, typer.Argument(ge=0.0)],
    monthly_contribution: Annotated[float, typer.Option(ge=0.0)] = 0.0,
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
            Decimal(str(desired_value)),
            Decimal(str(percent_rate)),
            Decimal(str(initial_value)),
            Decimal(str(monthly_contribution)),
        )
    )


@app.command(no_args_is_help=True)
def deflated_result(
    value: Annotated[float, typer.Argument(ge=0.0)],
    inflation_rate: Annotated[float, typer.Argument(ge=0.0)],
    years: Annotated[float, typer.Argument(ge=0.0)],
) -> None:
    """Deflates the current value of money to its past value.

    Args:
        value: Original current day value
        inflation_rate: The currency average yearly inflation rate
        years: Number of years to deflate the input value to
    """
    print_decimal_dp(
        deflate_value(
            Decimal(str(value)),
            Decimal(str(inflation_rate)),
            Decimal(str(years)),
        )
    )


@app.command(no_args_is_help=True)
def payoff_years(
    initial_debt: Annotated[float, typer.Argument(ge=0.0)],
    interest_rate: Annotated[float, typer.Argument(ge=0.0)],
    monthly_payment: Annotated[float, typer.Argument(ge=0.0)],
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
            Decimal(str(initial_debt)),
            Decimal(str(interest_rate)),
            Decimal(str(monthly_payment)),
        )
    )


@app.command(no_args_is_help=True)
def payoff_minimum(
    initial_debt: Annotated[float, typer.Argument(ge=0.0)],
    interest_rate: Annotated[float, typer.Argument(ge=0.0)],
    years: Annotated[float, typer.Argument(ge=0.0)],
) -> None:
    """Calculate monthly payment required to pay off debt.

    Args:
        initial_debt: The initial debt value
        interest_rate: The interest rate of the debt/loan
        years: Target number of years to pay off the debt/loan
    """
    print_decimal_dp(
        calc_debt_monthly_payments(
            Decimal(str(initial_debt)),
            Decimal(str(interest_rate)),
            Decimal(str(years)),
        )
    )
