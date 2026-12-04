# Grocery cart. Use a list of dicts: {"item": "rice", "price": 120, "qty": 2}.

#Compute the total.
#Apply a 10% discount if the total is above 1000.
#Find the most expensive item.
#Print a clean receipt.

cart = [
    {"item": "rice", "price": 1200, "qty": 2},
    {"item": "oil", "price": 180, "qty": 1},
    # add 2 more
]
def print_receipt(cart):
    subtotal = 0
    top_item = ""
    top_price = 0
    discount = 0
    for item in cart:    
        line_total = item["price"] * item["qty"]
        print(f"{item['item']:<10} | x{item['qty']:<3} |{item['price']:<6} |  {line_total:>8}")
        subtotal += line_total

        if item['price'] > top_price:
            top_price = item['price']
            top_item = item["item"]

    if subtotal > 1000:
            discount = subtotal * 0.1
            print(f"Discount: {discount}")
            subtotal -= discount
    else:
        print("No discount applied.")

    total = subtotal
    print("---------------------")
    print(f"Subtotal: {subtotal:>10}")
    print(f"Discount: {discount:>10.0f}")
    print(f"Total:    {total:>10.0f}")
    print(f"Most expensive item: {top_item} ({top_price})")


    
print_receipt(cart)




