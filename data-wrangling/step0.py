order = {"id": 1,
         "item": "tea",
         "price": 2.50,
         "paid": True}

print(order["item"]) # name of item
print(f"Price of two items: {2 * order["price"]}") # price of two of the item
order["price"] = 2.80 # new price
print(len(order)) # no. of keys

order["size"] = "small" # adding new field
print(len(order)) # new no. of keys

print(order["type"]) # printing item in dictionary that does not exist