prices = {"Silicone": 480, "Glass Sheet": 4500, "Sealant Gun": 1200,
          "Aluminium Frame": 2200, "Rubber Gasket": 150}

# orders = []                       # test: empty
orders = [                          # test: full
    {"order_id": 101, "product": "Silicone", "qty": 3},
    {"order_id": 102, "product": "Glass Sheet", "qty": 1},
    {"order_id": 103, "product": "Mirror", "qty": 2},
    {"order_id": 104, "product": "Sealant Gun", "qty": 4},
    {"order_id": 105, "product": "Window Lock", "qty": 5},
]

rejected = []
total = 0
loaded = 0

if len(orders) > 0:                                  # change 1: catches the empty list
    for order in orders:
        order_id = order["order_id"]
        product = order["product"]
        qty = order["qty"]
        price = prices.get(product)
        if price is None:                            # the one place None can appear
            print(f"REJECTED {order_id}: price not found for {product}")
            rejected.append({"order_id": order_id,
                             "reason": f"price not found for {product}"})
        else:
            loaded += 1
            row_total = price * qty
            print(f"Loaded {order_id}: {product} x{qty} = {row_total:,.2f}")
            total += row_total

    # change 2: the summary is indented, so it is inside the if
    reject_rate = len(rejected) / len(orders) * 100      # change 3: len(rejected)
    print(f"Loaded: {loaded} orders, total {total:,.2f}")
    print(f"Rejected: {len(rejected)} orders")
    print(f"Reject rate: {reject_rate:.1f}%")

    if reject_rate > 5:
        print("WARNING: reject rate above 5% — check the price list before loading")
        for row in rejected:                             # change 4: no useless None checks
            print(f"{row['order_id']}: {row['reason']}")
else:
    print("No data available for orders")