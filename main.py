from pyscript import display

def place_order(event=None):
    menu = {
        "burger": ("Burger ($5)", 5),
        "pizza": ("Pizza ($8)", 8),
        "salad": ("Salad ($4)", 4),
        "pasta": ("Pasta ($7)", 7),
        "chicken": ("Chicken ($6)", 6),
        "soup": ("Soup ($3)", 3)
    }
   
    items = [name for key, (name, price) in menu.items() if display(key).checked]
    total = sum(price for key, (name, price) in menu.items() if display(key).checked)

    customer_details = {
        "name": display("name").value,
        "address": display("address").value,
        "contact": display("contact").value
    }
    result = (
        f"<b>Name:</b> {customer_details['name']}<br>"
        f"<b>Address:</b> {customer_details['address']}<br>"
        f"<b>Contact:</b> {customer_details['contact']}<br>"
        f"<b>Items Ordered:</b><br> {'<br>'.join(items) if items else 'No items'}<br>"
        f"<b>Total:</b> ${total}"
    )
    display("order-result").value = result