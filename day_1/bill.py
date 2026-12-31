product_name=input("Enter the product name:\t")
product_price=float(input("Enter the product price:\t"))
product_quantity=int(input("Enter the product quantity:\t"))

print("\n\n")


print("\t\t***Total bill***\n\n")

print(f"\tProduct name:{product_name}")
print(f"\n\tProduct price:{product_price}")
print(f"\n\tProduct quantity:{product_quantity}")
print(f"\n\tTotal: {product_quantity * product_price}")

