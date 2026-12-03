# Create a shopping cart program.
# Raise an exception if the quantity is zero, negative or greater than available stock.

try:
    stock = 10
    quantity = 15

    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    if quantity > stock:
        raise Exception("Not enough stock available")

    print("Order placed successfully")

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Error:", e)

finally:
    print("Shopping process completed")