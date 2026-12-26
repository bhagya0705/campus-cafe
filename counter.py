"""A small campus cafe simulation. Run with python counter.py."""

from orders import cancel_order, checkout


def place_order() -> str:
    """Buy lunch with a student card and a 100 rupee note."""
    return checkout(42, {"sandwich": 1, "chai": 1}, student=True, cash=100)


def request_refund() -> str:
    """Cancel the same lunch after preparation."""
    return cancel_order({"sandwich": 1, "chai": 1}, student=True, prepared=True)


if __name__ == "__main__":
    print(place_order())
    print(request_refund())
