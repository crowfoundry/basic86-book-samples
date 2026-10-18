# TASK: A tiny adventure
# POINTS: 20
# BOOK: 25
# GOAL: Make a text adventure from a dict of rooms. Each room has a
# description and its exits (a dict of direction to room). Read commands
# until quit: a direction moves you if there is an exit, look repeats
# the description, take picks up the biscuit if it is here, and unknown
# commands get a polite reply. Finding Option in room 14 with the
# biscuit ends the game.
# INPUT:
# west
# north
# east
# take
# look
# west
# south
# east
# quit
# END
# EXPECT:
# You are in the hall. Doors: north, east.
# > You cannot go west.
# > You are in the library. Doors: south, east.
# > You are in the storeroom. Doors: west.
# > You take the biscuit.
# > You are in the storeroom. Doors: west.
# > You are in the library. Doors: south, east.
# > You are in the hall. Doors: north, east.
# > You are in room 14. Doors: west.
# Option eats the biscuit. You win!
# END
# A tiny adventure
rooms = {
    "hall": {
        "description": "You are in the hall.",
        "exits": {"north": "library", "east": "room 14"},
    },
    "library": {
        "description": "You are in the library.",
        "exits": {"south": "hall", "east": "storeroom"},
    },
    "storeroom": {
        "description": "You are in the storeroom.",
        "exits": {"west": "library"},
    },
    "room 14": {
        "description": "You are in room 14.",
        "exits": {"west": "hall"},
    },
}

here = "hall"
has_biscuit = False  # the biscuit is in the storeroom
room = rooms[here]
print(room["description"], "Doors:", ", ".join(room["exits"]) + ".")
# TODO: read commands with input("> ") until quit:
# directions, look, take, and a polite reply for
# anything else. Option in room 14 + biscuit = win.
