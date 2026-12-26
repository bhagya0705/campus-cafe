"""Printable messages for the pickup counter."""


class Receipt:
    """Display an order number, bill and change."""

    def heading(self, number: int) -> str:
        return f"Campus Cafe #{number}"

    def render(self, number: int, amount: int, change: int) -> str:
        """Format a pickup receipt using the shared heading."""
        return f"{self.heading(number)} | Total Rs {amount} | Change Rs {change}"


def cancellation_message(refund: int) -> str:
    """Tell the customer how much money they get back."""
    return f"Cancelled | Refund Rs {refund}"


def print_receipt(number: int, amount: int, change: int) -> str:
    """Create a receipt. The chained method call needs runtime type information."""
    return Receipt().render(number, amount, change)
