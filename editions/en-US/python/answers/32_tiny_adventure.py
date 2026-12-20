# A tiny adventure: a dict of rooms, each
# with a description and a dict of exits.
rooms = {
    "hall": {
        "description":
            "You are in the hall.",
        "exits": {"north": "library",
                  "east": "room 14"},
    },
    "library": {
        "description":
            "You are in the library.",
        "exits": {"south": "hall",
                  "east": "storeroom"},
    },
    "storeroom": {
        "description":
            "You are in the storeroom.",
        "exits": {"west": "library"},
    },
    "room 14": {
        "description":
            "You are in room 14.",
        "exits": {"west": "hall"},
    },
}


def describe(here):
    room = rooms[here]
    doors = ", ".join(room["exits"])
    print(room["description"], "Doors:",
          doors + ".")


here = "hall"
biscuit_in = "storeroom"  # where it lies
has_biscuit = False
describe(here)
while True:
    command = input("> ")
    exits = rooms[here]["exits"]
    if command == "quit":
        print("Bye!")
        break
    elif command in exits:
        here = exits[command]
        describe(here)
    elif command == "look":
        describe(here)
    elif command == "take":
        if here == biscuit_in:
            has_biscuit = True
            biscuit_in = ""
            print("You take the biscuit.")
        else:
            print("There is no biscuit here.")
    elif command in ["north", "south",
                     "east", "west"]:
        print(f"You cannot go {command}.")
    else:
        print("Sorry, I do not understand.")
    if here == "room 14" and has_biscuit:
        print("Option eats the biscuit.",
              "You win!")
        break
