"""Compute the bill for one basket."""

from menu import item_price as unit_price


def basket_subtotal(basket: dict[str, int]) -> int:
    """Add up the cost of all items before discounts."""
    if not basket:
        raise ValueError("Empty basket")
    total = 0
    for item, quantity in basket.items():
        if type(quantity) is not int or quantity < 1:
            raise ValueError("Quantity must be a positive integer")
        total += unit_price(item) * quantity
    return total


def student_discount(subtotal: int, student: bool) -> int:
    """Students save ten percent on orders of at least 100 rupees."""
    if student and subtotal >= 100:
        return subtotal // 10
    return 0


def order_total(basket: dict[str, int], student: bool) -> int:
    """Calculate the amount due after applying the campus offer."""
    subtotal = basket_subtotal(basket)
    return subtotal - student_discount(subtotal, student)
