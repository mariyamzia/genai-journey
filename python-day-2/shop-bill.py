# Shop bill claculator

name = input("Enter the product name: ")
price = float(input("Enter the price of the product: "))
quantity = int(input("Number of products: "))
tax_rate = 0.10
sub_total = price*quantity
tax = sub_total*tax_rate
total = sub_total+tax
print(f"Item: {name}\nSubtotal: Rs {sub_total:,.2f}\nTax: Rs {tax:,.2f}\nTotal: Rs {total:,.2f}")