name = input("Enter product name: ")
price = float(input("Enter price: "))
discount = float(input("Enter discount rate (in %): "))

final_price = price - (price * discount / 100)

print("Final price of", name, "is:", final_price)