# Campus Cafe

A campus lunch counter in six Python files. A sandwich costs Rs 80 and chai costs Rs 20. A student buying both pays Rs 90 and gets Rs 10 change from a Rs 100 note. Cancelling after preparation returns Rs 45.

Run `python counter.py` with Python 3.11 or newer. No external packages are required. This is a simulation with a fixed menu, no payment service and no saved orders.

## Explore in CodeAtlas

Analyze https://github.com/bhagya0705/campus-cafe and open the graph. Start at `counter.py`. Arrows point from caller to callee.

```text
place_order    -> checkout     -> order_total -> basket_subtotal -> item_price
request_refund -> cancel_order -> order_total -> student_discount

Both paths reach the same order_total function, which calls both helpers.
```

- **Overview** should show 6 Python files and 16 symbols, including a class and its methods. The current CodeAtlas resolver finds 13 distinct call edges.
- **Graph** follows an imported alias from pricing.py to menu.py and module-qualified calls from orders.py to payments.py. Look for the edge from Receipt.render to Receipt.heading. The analyzer can resolve self.heading(), but the chained call Receipt().render() is a known gap.
- **Impact** on item_price should reach basket_subtotal at distance 1, order_total at 2, checkout and cancel_order at 3, then place_order and request_refund at 4. Try list_menu as a control with zero callers.
- **Keyword search** for `student_discount` should lead to pricing.py.
- **Semantic search** for “How much money do I get back if the kitchen has made my food?” targets refund_amount. Compare its rank with keyword and hybrid search.
- **Chat** asks “Why does cancelling a prepared student lunch worth Rs 100 return Rs 45?” Check the citations for the discount in pricing.py and refund rule in payments.py. For a question outside the evidence, ask which database stores the orders.

## Executable examples

Run `python -m doctest -v README.md` from this directory. The tests live here so they add no callers to the Python graph.

```pycon
>>> from counter import place_order, request_refund
>>> from orders import cancel_order, checkout
>>> from pricing import basket_subtotal, student_discount
>>> from menu import list_menu
>>> place_order()
'Campus Cafe #42 | Total Rs 90 | Change Rs 10'
>>> request_refund()
'Cancelled | Refund Rs 45'
>>> cancel_order({"coffee": 2}, student=True, prepared=False)
'Cancelled | Refund Rs 90'
>>> checkout(7, {"coffee": 2}, student=False, cash=100)
'Campus Cafe #7 | Total Rs 100 | Change Rs 0'
>>> student_discount(99, True)
0
>>> student_discount(100, True)
10
>>> list_menu()
['chai', 'coffee', 'sandwich']
>>> checkout(1, {"coffee": 1}, student=False, cash=49)
Traceback (most recent call last):
...
ValueError: Insufficient cash
>>> basket_subtotal({})
Traceback (most recent call last):
...
ValueError: Empty basket
>>> basket_subtotal({"chai": 0})
Traceback (most recent call last):
...
ValueError: Quantity must be a positive integer
>>> basket_subtotal({"pizza": 1})
Traceback (most recent call last):
...
ValueError: Unknown menu item

```
