x, y, z = input("Expression: ").split()

x = float(x)
z = float(z)
total = 0

if y == "+":
    total = x + z
elif y == "-":
    total = x - z
elif y == "*":
    total = x * z
elif y == "/":
    total = x / z

print(f"{total:.1f}")
