orders = [{"id":1, "item":"tea", "price": 2.50, "paid":True},
          {"id":2, "item":"coffee", "price": 3.00, "paid":True},
          {"id":3, "item":"cake", "price": 4.50, "paid":False},
          {"id":4, "item":"tea", "price": 2.50, "paid":True},
          {"id":5, "item":"coffee", "price": 3.00, "paid":False},
          {"id":6, "item":"tea", "price": 2.50, "paid":True}]

total_amount = 0
for order in orders:
    print(order["item"], end = " ")
    total_amount += order["price"]
    
paid = 0
paid_total = 0
unpaid = []
for order in orders:
    if order["paid"]:
        paid += 1
        paid_total += float(order["price"])
    else:
        unpaid.append(order)

print("\n")
print(f"Total price of all orders: {total_amount}")
print(f"Number of paid orders: {paid}")
print(f"Total paid price: {paid_total}")
print(unpaid)