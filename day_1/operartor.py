# **=>power , % => mod
# print(2**10)
# and ,or ,not operator
a = 2
b = 3
# print(a==b)
# if(a == 2 and b == 3):
#     print("equal")
# else:
#     print("Not equal")

# if(a >= 5 or b == 3):
#     print("equal")
# else:
#     print("Not equal")

# if(not(a==20)):
#     print("equal from not ")
# else:
#     print("Not equal")


# a ="nest"
# print("n" in a)
# print("a" not in a )


a = int(input("Enter first number\t"))
b = int(input("Enter second number\t"))


sum = a + b
diff = a - b
mul = a * b
div = a / b
mod=a%b
pow=a**b
floor_div=a//b



print(f"Sum of {a} and {b} is: {sum}")
print(f"mod of {a} and {b} is: {mod}")
print(f"pow of {a} and {b} is: {pow}")
print(f"floor_div of {a} and {b} is: {floor_div}")


print(f"diff of {a} and {b} is: {diff}")
print(f"mul of {a} and {b} is: {mul}")
print(f"div of {a} and {b} is: {int(div)}")
