def calculate_total(orders, menu):

    total = 0

    for order in orders:

        product = order["product"]
        quantity = order["quantity"]

        total += menu[product] * quantity

    return total


def calculate_discount(total):

    if total > 1000000:
        discount = total * 0.10
    else:
        discount = 0

    return discount


def print_invoice(orders, menu):

    if not orders:
        print("No orders available.")
        return

    total = calculate_total(orders, menu)
    discount = calculate_discount(total)
    final_amount = total - discount

    print("\n========== Coffee Shop Invoice ==========")

    for order in orders:

        product = order["product"]
        quantity = order["quantity"]
        price = menu[product]

        item_total = price * quantity

        print(f"Product: {product}")
        print(f"Quantity: {quantity}")
        print(f"Unit Price: {price:,} Toman")
        print(f"Total: {item_total:,} Toman")
        print("-----------------------------------------")

    print(f"Total Amount: {total:,.0f} Toman")
    print(f"Discount: {discount:,.0f} Toman")
    print(f"Final Amount: {final_amount:,.0f} Toman")

    print("=========================================")