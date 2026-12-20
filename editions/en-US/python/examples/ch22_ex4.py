def card(name, sender="the club", width=24):
    print("-" * width)
    print(f"Happy birthday, {name}!")
    print(f"From {sender}.")

card("Lina")
card(width=16, sender="Edgar", name="Option")
