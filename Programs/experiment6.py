# Sample grocery prices (in rupees) and quantities
item_prices = [50, 30, 20]
quantities = [2, 3, 5]
discount_rate = 10  # percent
tax_rate = 5        # percent

subtotal = sum(price * quantity for price, quantity in zip(item_prices, quantities))
discount = subtotal * discount_rate / 100
discounted_total = subtotal - discount
tax = discounted_total * tax_rate / 100
total_cost = discounted_total + tax

print(f"Subtotal: Rs. {subtotal:.2f}")
print(f"Discount: Rs. {discount:.2f}")
print(f"Tax: Rs. {tax:.2f}")
print(f"Total cost: Rs. {total_cost:.2f}")
