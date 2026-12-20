# AUFGABE: Ein winziges Abenteuer
# PUNKTE: 20
# BUCH: 25
# ZIEL: Bau ein Textabenteuer aus einem dict mit Räumen. Jeder Raum hat eine
# Beschreibung und seine Ausgänge (ein dict von Richtung zu Raum). Lies
# Befehle bis ende: Eine Richtung bringt dich weiter, wenn es dort einen
# Ausgang gibt, schau wiederholt die Beschreibung, nimm hebt den Keks
# auf, wenn er hier liegt, und unbekannte Befehle bekommen eine höfliche
# Antwort. Wer Option in Raum 14 mit dem Keks findet, hat gewonnen.
# EINGABE:
# westen
# norden
# osten
# nimm
# schau
# westen
# süden
# osten
# ende
# ENDE
# ERWARTET:
# Du bist im Flur. Türen: norden, osten.
# > Nach westen geht es nicht.
# > Du bist in der Bibliothek. Türen: süden, osten.
# > Du bist im Abstellraum. Türen: westen.
# > Du nimmst den Keks.
# > Du bist im Abstellraum. Türen: westen.
# > Du bist in der Bibliothek. Türen: süden, osten.
# > Du bist im Flur. Türen: norden, osten.
# > Du bist in Raum 14. Türen: westen.
# Option frisst den Keks. Gewonnen!
# ENDE
# Ein winziges Abenteuer
raeume = {
    "Flur": {
        "beschreibung": "Du bist im Flur.",
        "ausgaenge": {"norden": "Bibliothek",
                      "osten": "Raum 14"},
    },
    "Bibliothek": {
        "beschreibung": "Du bist in der Bibliothek.",
        "ausgaenge": {"süden": "Flur",
                      "osten": "Abstellraum"},
    },
    "Abstellraum": {
        "beschreibung": "Du bist im Abstellraum.",
        "ausgaenge": {"westen": "Bibliothek"},
    },
    "Raum 14": {
        "beschreibung": "Du bist in Raum 14.",
        "ausgaenge": {"westen": "Flur"},
    },
}

hier = "Flur"
hat_keks = False  # der Keks liegt im Abstellraum
raum = raeume[hier]
print(raum["beschreibung"], "Türen:",
      ", ".join(raum["ausgaenge"]) + ".")
# TODO: Lies Befehle mit input("> ") bis ende:
# Richtungen, schau, nimm und eine höfliche Antwort
# auf alles andere. Option in Raum 14 + Keks =
# gewonnen.
