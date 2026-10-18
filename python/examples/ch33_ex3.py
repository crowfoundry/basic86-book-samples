def share(biscuits, dogs):
    if biscuits < 0:
        why = "biscuits cannot be negative"
        raise ValueError(why)
    return biscuits // dogs

for biscuits, dogs in [(12, 3), (-5, 2),
                      (9, 0)]:
    try:
        each = share(biscuits, dogs)
        print(f"{biscuits} for {dogs}: {each}")
    except ValueError as e:
        print("Refused:", e)
    except ZeroDivisionError as e:
        print("No dogs today:", e)
