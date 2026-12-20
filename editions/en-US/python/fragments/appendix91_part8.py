try:
    price = int(line)
except ValueError as e:
    print("Not a price:", e)
finally:
    print("Always")
raise ValueError("biscuits cannot be negative")
assert average([7]) == 7, "one mark"
