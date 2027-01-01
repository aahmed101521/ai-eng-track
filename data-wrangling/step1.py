orders = [{"id":1, "item":"tea", "price": 2.50, "paid":True},
          {"id":2, "item":"coffee", "price": 3.00, "paid":True},
          {"id":3, "item":"cake", "price": 4.50, "paid":False},
          {"id":4, "item":"tea", "price": 2.50, "paid":True},
          {"id":5, "item":"coffee", "price": 3.00, "paid":False},
          {"id":6, "item":"tea", "price": 2.50, "paid":True}]

for order in orders:
    print(order["item"], end = " ")
    
paid = 0
unpaid = []
for order in orders:
    if order["paid"]:
        paid += 1
    else:
        unpaid.append(order)

print(f"Number of paid orders: {paid}")
print(unpaid)