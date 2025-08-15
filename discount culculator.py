original_price = float(input("Enter the original price of the item: "))
discount = float(input("Enter the discount percentage: "))

def calculate_discount(original_price, discount_percentage):
    discount_amount = original_price * (discount_percentage / 100)
    final_price = original_price - discount_amount
    return final_price

try:
    final_price = calculate_discount(original_price, discount)

    if discount >= 20:
            print(f"Discount applied! Final price: {final_price:.2f}")
    else:
            print(f"No discount applied. Final price: {original_price:.2f}")
except ValueError:
    print("Please enter valid numeric values for price and discount.")
# discount_culculator.py
# This script calculates the final price after applying a discount if applicable.