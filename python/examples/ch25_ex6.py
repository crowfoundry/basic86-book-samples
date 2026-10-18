rooms = {
    "hall": {"north": "library"},
    "library": {"south": "hall",
                "east": "storeroom"},
    "storeroom": {"west": "library"},
}
here = "hall"
while True:
    print("You are in the", here + ".")
    command = input("> ")
    if command == "stop":
        break
    doors = rooms[here]
    if command in doors:
        here = doors[command]
    else:
        print("No door to the", command + ".")
