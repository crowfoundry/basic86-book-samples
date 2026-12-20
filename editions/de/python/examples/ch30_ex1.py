def rufen(text):
    return text.upper() + "!"

sagen = rufen
print(sagen("der Nächste bitte"))
for aufgabe in [rufen, len]:
    print(aufgabe("Raum 14"))
