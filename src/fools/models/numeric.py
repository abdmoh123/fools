"""A custom generic numerical type that allows mixing decimals with floats.

Made because I couldn't cast a decimal to a generic Number type.
"""

from __future__ import annotations

from decimal import Decimal
from functools import total_ordering
from typing import final, override

# Needed because for some reason I can't assign Decimal to Number variables
type RawNumeric = int | float | Decimal
type Numerical = Numeric | RawNumeric


def _to_decimal(value: RawNumeric) -> Decimal:
    return value if isinstance(value, Decimal) else Decimal(str(value))


@final
@total_ordering
class Numeric:
    """Wrapper class for all numbers including Decimal, floats and ints.

    Attributes:
        value: The raw inner numeric value (readonly)
    """

    def __init__(self, value: Numeric | RawNumeric) -> None:
        """Constructor for the numeric wrapper class."""
        self._inner: RawNumeric = (
            value.value if isinstance(value, Numeric) else value
        )

    def __add__(self, other: Numeric | RawNumeric) -> Numeric:
        """Adds 2 numerical values.

        Args:
            other: The rhs value to add

        Returns:
            The sum of the 2 values
        """
        otherNum = Numeric(other)

        # Decimal cases
        if isinstance(self.value, Decimal):
            return Numeric(self.value + otherNum.as_decimal)
        if isinstance(otherNum.value, Decimal):
            return Numeric(self.as_decimal + otherNum.value)

        return Numeric(self.value + otherNum.value)

    # Addition doesn't care about order
    __radd__ = __add__

    def __sub__(self, other: Numeric | RawNumeric) -> Numeric:
        """Subtracts 2 numerical values.

        Args:
            other: The rhs value to subtract away

        Returns:
            The subtraction result of the 2 values
        """
        otherNum = Numeric(other)

        # Decimal cases
        if isinstance(self.value, Decimal):
            return Numeric(self.value + otherNum.as_decimal)
        if isinstance(otherNum.value, Decimal):
            return Numeric(self.as_decimal + otherNum.value)

        return Numeric(self.value + otherNum.value)

    def __rsub__(self, other: RawNumeric) -> Numeric:
        """Subtraction when this class instance is on right hand side.

        Args:
            other: The current instance is subtracted from this lhs value

        Returns:
            The subtraction result of the 2 values
        """
        if isinstance(self.value, Decimal):
            return Numeric(_to_decimal(other) - self.value)
        if isinstance(other, Decimal):
            return Numeric(other - self.as_decimal)

        return Numeric(other - self.value)

    def __mul__(self, other: Numeric | RawNumeric) -> Numeric:
        """Multiplies 2 numerical values.

        Automatically handles multiplying Decimals with floats.

        Args:
            other: The rhs value to multiply with

        Returns:
            The product of the 2 values
        """
        otherNum = Numeric(other)

        # Decimal cases
        if isinstance(self.value, Decimal):
            return Numeric(self.value * otherNum.as_decimal)
        if isinstance(otherNum.value, Decimal):
            return Numeric(self.as_decimal * otherNum.value)

        return Numeric(self.value * otherNum.value)

    # Multiplication doesn't care about order
    __rmul__ = __mul__

    def __truediv__(self, other: Numeric | RawNumeric) -> Numeric:
        """Divides self by a given value.

        Args:
            other: The rhs value to divide with

        Returns:
            The division result
        """
        otherNum = Numeric(other)

        # Decimal cases
        if isinstance(self.value, Decimal):
            return Numeric(self.value / otherNum.as_decimal)
        if isinstance(otherNum.value, Decimal):
            return Numeric(self.as_decimal / otherNum.value)

        return Numeric(self.value / otherNum.value)

    def __rtruediv__(self, other: RawNumeric) -> Numeric:
        """Divides the given value by self.

        Args:
            other: The value that is divided by this class instance

        Returns:
            The division result
        """
        if isinstance(self.value, Decimal):
            return Numeric(_to_decimal(other) / self.value)
        if isinstance(other, Decimal):
            return Numeric(other / self.as_decimal)

        return Numeric(other / self.value)

    @override
    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, (Numeric, int, float, Decimal)):
            return NotImplemented

        # Works on all types
        return self.as_decimal == Numeric(other).as_decimal

    def __lt__(self, other: Numeric | RawNumeric, /) -> bool:
        """Checks if self is less than the given value.

        Args:
            other: The value to compare against

        Returns:
            True if self is less than the given value, False otherwise
        """
        return self.as_decimal < Numeric(other).as_decimal

    @override
    def __hash__(self) -> int:
        return hash(Decimal(str(self.value)))

    @override
    def __repr__(self) -> str:
        return f"Numeric('{self.value}')"

    @override
    def __str__(self) -> str:
        return str(self.value)

    @property
    def as_decimal(self) -> Decimal:
        """Returns a Decimal representation of itself.

        Returns:
            The inner value as a Decimal type
        """
        return _to_decimal(self.value)

    @property
    def value(self) -> RawNumeric:
        """Gets the raw underlying numeric value.

        Returns:
            The raw inner value
        """
        return self._inner
