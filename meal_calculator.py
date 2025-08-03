# Ask the user how much the food cost
meal_cost = float(input("Enter the charge for the food: $"))

# Calculate the tip and tax
tip = meal_cost * 0.18
tax = meal_cost * 0.07

# Calculate the total amount
total = meal_cost + tip + tax

# Print the results
print(f"Tip (18%): ${tip:.2f}")
print(f"Tax (7%): ${tax:.2f}")
print(f"Total bill: ${total:.2f}")