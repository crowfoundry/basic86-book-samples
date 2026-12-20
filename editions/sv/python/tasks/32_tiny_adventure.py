# UPPGIFT: Ett litet äventyr
# POÄNG: 20
# BOK: 25
# MÅL: Gör ett textäventyr av en dict med rum. Varje rum har en beskrivning
# och sina utgångar (en dict från riktning till rum). Läs in kommandon
# tills det kommer sluta: en riktning flyttar dig om det finns en
# utgång, titta upprepar beskrivningen, ta plockar upp kexet om det
# ligger här, och okända kommandon får ett artigt svar. Att hitta Option
# i sal 14 med kexet avslutar spelet.
# INDATA:
# väster
# norr
# öster
# ta
# titta
# väster
# söder
# öster
# sluta
# SLUT
# FÖRVÄNTAT:
# Du är i korridoren. Dörrar: norr, öster.
# > Du kan inte gå åt väster.
# > Du är i biblioteket. Dörrar: söder, öster.
# > Du är i förrådet. Dörrar: väster.
# > Du tar kexet.
# > Du är i förrådet. Dörrar: väster.
# > Du är i biblioteket. Dörrar: söder, öster.
# > Du är i korridoren. Dörrar: norr, öster.
# > Du är i sal 14. Dörrar: väster.
# Option äter upp kexet. Du vann!
# SLUT
# Ett litet äventyr
rummen = {
    "korridor": {
        "beskrivning": "Du är i korridoren.",
        "utgångar": {"norr": "bibliotek", "öster": "sal 14"},
    },
    "bibliotek": {
        "beskrivning": "Du är i biblioteket.",
        "utgångar": {"söder": "korridor", "öster": "förråd"},
    },
    "förråd": {
        "beskrivning": "Du är i förrådet.",
        "utgångar": {"väster": "bibliotek"},
    },
    "sal 14": {
        "beskrivning": "Du är i sal 14.",
        "utgångar": {"väster": "korridor"},
    },
}

har = "korridor"
har_kex = False  # kexet ligger i förrådet
rum = rummen[har]
print(rum["beskrivning"], "Dörrar:", ", ".join(rum["utgångar"]) + ".")
# TODO: läs kommandon med input("> ") tills det
# kommer sluta: riktningar, titta, ta, och ett
# artigt svar på allt annat. Option i sal 14 +
# kex = vinst.
