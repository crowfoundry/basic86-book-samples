# Edgars skog: en funktion, fem träd.
import zm801


def rita_trad(x, hojd):
    """En orange stam med en grön krona."""
    topp = 90 - hojd  # y växer nedåt
    zm801.rect(x - 2, topp, 4, hojd, 6,
               fill=True)
    zm801.circle(x, topp, 8, 2, fill=True)


zm801.screen()
rita_trad(20, 20)
rita_trad(50, 30)
rita_trad(80, 25)
rita_trad(110, 35)
rita_trad(140, 15)
print("5 träd planterade")
