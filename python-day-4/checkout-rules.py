# Checkout rules for a small online shop

order = float(input("Enter the total price of order: "))
customer = input("Customer type: new/regular: ").strip().lower()
delivery = input("Delivery type: standard/express: ").strip().lower()

if customer=="new":
    discount = order*0.10
elif customer=="regular" and order>=5000:
    discount = order*0.05
else:
    discount = 0


discount_total = order-discount

if discount_total >=3000:
    fee = 0
else:
    fee = 250


if delivery=="express":
    fee = fee+300

final_ammount = discount_total+fee

print(f"Discount: Rs {discount:,.2f}")
print(f"Delivery fee: Rs {fee:,.2f}")
print(f"Final amount: Rs {final_ammount:,.2f}")

