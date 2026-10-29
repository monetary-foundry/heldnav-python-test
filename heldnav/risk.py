from .models import BorrowResult


def evaluate_borrow(
    collateral_value: int,
    existing_debt: int,
    additional_borrow: int,
    max_ltv_bps: int,
) -> BorrowResult:
    """Check whether a proposed borrow remains within the collateral limit.

    Money values use the same unit and are assumed to be non-negative.
    Raise ValueError if max_ltv_bps is greater than 10_000.
    """
    # TODO: reject invalid LTV, calculate max debt and total debt, and return the result.
    raise NotImplementedError("Implement evaluate_borrow")
