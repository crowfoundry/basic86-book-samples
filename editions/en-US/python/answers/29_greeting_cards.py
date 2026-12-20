# Greeting cards with default values.
def card(name, sender="the club", width=24):
    inside = width - 2  # room between the |s
    edge = "+" + "-" * inside + "+"
    top = "Happy birthday".center(inside)
    middle = (name + "!").center(inside)
    bottom = ("from " + sender).center(inside)
    print(edge)
    print("|" + top + "|")
    print("|" + middle + "|")
    print("|" + bottom + "|")
    print(edge)


card("Lina")
card("Option", sender="Edgar")
card("Pia", width=16)
