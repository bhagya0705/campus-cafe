"""Counter operations. The menu and student status stay fixed for this demo."""

import payments
from pricing import order_total
from receipts import print_receipt, cancellation_message


def checkout(number: int, basket: dict[str, int], student: bool, cash: int) -> str:
    """Charge a customer and print the pickup receipt."""
    amount = order_total(basket, student)
    change = payments.collect_cash(amount, cash)
    return print_receipt(number, amount, change)


def cancel_order(basket: dict[str, int], student: bool, prepared: bool) -> str:
    """Recalculate the original bill and apply the kitchen refund policy."""
    amount = order_total(basket, student)
    refund = payments.refund_amount(amount, prepared)
    return cancellation_message(refund)
