"""Simulate cash settlement without external services."""


def collect_cash(amount: int, tendered: int) -> int:
    """Reject insufficient cash and return change for the customer."""
    if tendered < amount:
        raise ValueError("Insufficient cash")
    return tendered - amount


def refund_amount(amount: int, prepared: bool) -> int:
    """Return half the bill if the kitchen has already prepared the food."""
    return amount // 2 if prepared else amount
