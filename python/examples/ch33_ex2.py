def dog_years(text):
    try:
        age = int(text)
    except ValueError as e:
        print("Not a number:", e)
    else:
        print(age, "is", age * 7, "dog years")
    finally:
        print("(asked about", repr(text) + ")")

dog_years("4")
dog_years("four")
