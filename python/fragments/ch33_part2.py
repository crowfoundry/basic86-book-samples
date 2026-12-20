    line = input()
    try:
        price = int(line)
    except ValueError:
        print("Handled:", line, "is not a price")
        continue
