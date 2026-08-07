def final_price(price, discount):
    amount = price * discount / 100
    total = price - amount
    print("Final Price =", total)

price = int(input("Enter price: "))
discount = int(input("Enter discount (%): "))

final_price(price, discount)