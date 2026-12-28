cart = [
    {"item": "Laptop", "price": 55000, "quantity": 1, "category": "electronics"},
    {"item": "Headphones", "price": 2500, "quantity": 2, "category": "electronics"},
    {"item": "Notebook", "price": 120, "quantity": 5, "category": "stationery"},
    {"item": "Pen Set", "price": 80, "quantity": 10, "category": "stationery"},
    {"item": "T-Shirt", "price": 600, "quantity": 3, "category": "clothing"}
]


def calculate_item_total(price, quantity):
    return price * quantity


def apply_category_discount(item_total, category):
    if category == "electronics":
        discount = 0.10
    elif category == "clothing":
        discount = 0.15
    elif category == "stationery":
        discount = 0.05
    else:
        discount = 0

    return item_total - (item_total * discount)


def calculate_cart_total(cart):
    item_totals = []
    grand_before = 0
    grand_after = 0

    for item in cart:
        total = calculate_item_total(item["price"], item["quantity"])

        discounted_total = apply_category_discount(
            total, item["category"]
        )

        item_totals.append(discounted_total)
        grand_before += total
        grand_after += discounted_total

    return item_totals, grand_before, grand_after


def apply_bulk_discount(grand_total):
    if grand_total >= 50000:
        discount = 0.05
        discount_name = "5%"
    elif grand_total >= 20000:
        discount = 0.03
        discount_name = "3%"
    else:
        discount = 0
        discount_name = "0%"

    bulk_discount = grand_total * discount
    final_total = grand_total - bulk_discount

    return final_total, bulk_discount, discount_name


def print_bill(cart, item_totals, grand_before,
               grand_after, final_total, bulk_discount, discount_name):

    print("===== SHOPPING BILL =====")

    for i in range(len(cart)):
        item = cart[i]

        print(item["item"], "x", item["quantity"],
              "@", item["price"], "=", item_totals[i])
        print()

    print("--------------------------------")
    print("Grand Total (before discount):", grand_before)
    print("Grand Total (after category discount):", grand_after)
    print("Bulk Discount (" + discount_name + "):", bulk_discount)
    print("Final Payable Amount:", final_total)

    print("\nFirst 2 items :",
          ", ".join(x["item"] for x in cart[:2]))

    print("\nLast 1 item :",
          ", ".join(x["item"] for x in cart[-1:]))

    print("\nEvery 2nd item:",
          ", ".join(x["item"] for x in cart[::2]))



item_totals, grand_before, grand_after = calculate_cart_total(cart)

final_total, bulk_discount, discount_name = apply_bulk_discount(grand_after)

print_bill(cart, item_totals, grand_before,
           grand_after, final_total, bulk_discount, discount_name)