def main():
    time = input("What time is it? ")
    time_new = convert(time)
    if 7.0 <= time_new <= 8.0:
        print("breakfast time")
    elif 12.0 <= time_new <= 13.0:
        print("lunch time")
    elif 18.0 <= time_new <= 19.0:
        print("dinner time")


def convert(time):
    hours, mins = time.split(":")
    return float(hours) + (float(mins)/60)


if __name__ == "__main__":
    main()
