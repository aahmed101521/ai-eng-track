texts = input("camelCase: ")

print("snake_case : ", sep = "", end = "")
for text in texts:
    if text.isupper():
        text = text.lower()
        print("_" + text, sep ="", end = "")
    else:
        print(text, sep = "", end = "")
print()
