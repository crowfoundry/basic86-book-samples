regale = {"Pixelkunst": 7, "Stricken": 3,
          "Die Leuchtturmkatze": 12}
regale["Drachen"] = 9
regale["Pixelkunst"] = 2
del regale["Die Leuchtturmkatze"]
for titel, regal in regale.items():
    print(f"{titel:<12}Regal {regal}")
