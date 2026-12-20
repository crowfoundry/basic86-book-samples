etageres = {"L'art du pixel": 7, "Tricot": 3,
            "Le chat du phare": 12}
etageres["Dragons"] = 9
etageres["L'art du pixel"] = 2
del etageres["Le chat du phare"]
for titre, etagere in etageres.items():
    print(f"{titre:<16}étagère {etagere}")
