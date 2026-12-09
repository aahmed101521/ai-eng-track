def main():
    x = input("Provide tex: ")
    y = convert(x)
    print(y)


def convert(text):
    return text.replace(":)", "🙂").replace(":(", "🙁")

main()
