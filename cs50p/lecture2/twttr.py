text = input("Input: ")
print("Output: ", end ="")
for t in text:
    if t.lower() not in ["a", "e", "i", "o", "u"]:
        print(t, end = "")
print()
