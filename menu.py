"""Menu prices in whole rupees."""

PRICES = {"chai": 20, "sandwich": 80, "coffee": 50}


def item_price(item: str) -> int:
    """Look up the price of one menu item."""
    if item not in PRICES:
        raise ValueError("Unknown menu item")
    return PRICES[item]


def list_menu() -> list[str]:
    """Display available food and drinks in alphabetical order."""
    return sorted(PRICES)
