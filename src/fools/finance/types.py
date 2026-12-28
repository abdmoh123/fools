"""Custom type aliases."""

from decimal import Decimal

# Needed because for some reason I can't assign Decimal to Number variables
type Numeric = int | float | Decimal
