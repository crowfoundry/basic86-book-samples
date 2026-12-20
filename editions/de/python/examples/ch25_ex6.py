raeume = {
    "Flur": {"Norden": "Bibliothek"},
    "Bibliothek": {"Süden": "Flur",
                   "Osten": "Abstellraum"},
    "Abstellraum": {"Westen": "Bibliothek"},
}
hier = "Flur"
while True:
    print("Du bist hier:", hier)
    befehl = input("> ")
    if befehl == "stopp":
        break
    tueren = raeume[hier]
    if befehl in tueren:
        hier = tueren[befehl]
    else:
        print("Keine Tür nach", befehl + ".")
