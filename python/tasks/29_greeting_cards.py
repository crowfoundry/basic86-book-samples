# TASK: Greeting cards
# POINTS: 10
# BOOK: 22
# GOAL: Write card(name, sender="the club", width=24) that prints a framed
# card with three centred lines. Call it three ways: just a name, with
# sender=, and with width=.
# EXPECT:
# +----------------------+
# |    Happy birthday    |
# |        Lina!         |
# |    from the club     |
# +----------------------+
# +----------------------+
# |    Happy birthday    |
# |       Option!        |
# |      from Edgar      |
# +----------------------+
# +--------------+
# |Happy birthday|
# |     Pia!     |
# |from the club |
# +--------------+
# END
# Greeting cards
def card(name):
    # TODO: add sender and width with default values,
    # and centre all three lines.
    print("+----------------------+")
    print("|" + "Happy birthday" + "|")
    print("|" + name + "!" + "|")
    print("|" + "from the club" + "|")
    print("+----------------------+")


card("Lina")
# TODO: a card for Option from Edgar, and a card
# for Pia that is 16 wide.
