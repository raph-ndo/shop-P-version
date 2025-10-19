print("Hello welcome to the store")
item = input("what item will you be buying? ")
price = float(input("What is the price of your item: "))
quantity = int(input("How many of this item are you buying: "))

total = price * quantity

print(f"you are buying {item}")
print(f"Which costs £{price} and your getting {quantity} of them")
print(f"The total cost is £{total}")
