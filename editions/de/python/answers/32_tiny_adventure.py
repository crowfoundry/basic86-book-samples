# Ein winziges Abenteuer: ein dict mit Räumen,
# jeder mit Beschreibung und einem dict der
# Ausgänge.
raeume = {
    "Flur": {
        "beschreibung":
            "Du bist im Flur.",
        "ausgaenge": {"norden": "Bibliothek",
                      "osten": "Raum 14"},
    },
    "Bibliothek": {
        "beschreibung":
            "Du bist in der Bibliothek.",
        "ausgaenge": {"süden": "Flur",
                      "osten": "Abstellraum"},
    },
    "Abstellraum": {
        "beschreibung":
            "Du bist im Abstellraum.",
        "ausgaenge": {"westen": "Bibliothek"},
    },
    "Raum 14": {
        "beschreibung":
            "Du bist in Raum 14.",
        "ausgaenge": {"westen": "Flur"},
    },
}


def beschreibe(hier):
    raum = raeume[hier]
    tueren = ", ".join(raum["ausgaenge"])
    print(raum["beschreibung"], "Türen:",
          tueren + ".")


hier = "Flur"
keks_in = "Abstellraum"  # wo er liegt
hat_keks = False
beschreibe(hier)
while True:
    befehl = input("> ")
    ausgaenge = raeume[hier]["ausgaenge"]
    if befehl == "ende":
        print("Tschüss!")
        break
    elif befehl in ausgaenge:
        hier = ausgaenge[befehl]
        beschreibe(hier)
    elif befehl == "schau":
        beschreibe(hier)
    elif befehl == "nimm":
        if hier == keks_in:
            hat_keks = True
            keks_in = ""
            print("Du nimmst den Keks.")
        else:
            print("Hier ist kein Keks.")
    elif befehl in ["norden", "süden",
                    "osten", "westen"]:
        print(f"Nach {befehl} geht es nicht.")
    else:
        print("Tut mir leid, das verstehe ich",
              "nicht.")
    if hier == "Raum 14" and hat_keks:
        print("Option frisst den Keks.",
              "Gewonnen!")
        break
