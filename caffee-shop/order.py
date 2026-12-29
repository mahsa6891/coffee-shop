from Menu import menu

orders = []


def add_order():
    product = input("Enter product name: ").strip().lower()

    if product not in menu:
        print("Product not found in the menu.")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    orders.append({
        "product": product,
        "quantity": quantity
    })

    print("Order added successfully.")


def show_orders():

    if not orders:
        print("No orders have been registered yet.")
        return

    print("\n========== Orders ==========")

    for number, order in enumerate(orders, start=1):

        product = order["product"]
        quantity = order["quantity"]
        price = menu[product]

        print(f"{number}. Product: {product}")
        print(f"   Unit Price: {price:,} Toman")
        print(f"   Quantity: {quantity}")

    print("============================")