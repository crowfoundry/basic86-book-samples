hyllor = {"Pixelkonst": 7, "Stickning": 3,
          "Fyrtornskatten": 12}
hyllor["Drakar"] = 9
hyllor["Pixelkonst"] = 2
del hyllor["Fyrtornskatten"]
for titel, hylla in hyllor.items():
    print(f"{titel:<12}hylla {hylla}")
