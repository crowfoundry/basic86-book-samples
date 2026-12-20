# Ett litet äventyr: en dict med rum, vart
# och ett med en beskrivning och utgångar.
rummen = {
    "korridor": {
        "beskrivning":
            "Du är i korridoren.",
        "utgångar": {"norr": "bibliotek",
                     "öster": "sal 14"},
    },
    "bibliotek": {
        "beskrivning":
            "Du är i biblioteket.",
        "utgångar": {"söder": "korridor",
                     "öster": "förråd"},
    },
    "förråd": {
        "beskrivning":
            "Du är i förrådet.",
        "utgångar": {"väster": "bibliotek"},
    },
    "sal 14": {
        "beskrivning":
            "Du är i sal 14.",
        "utgångar": {"väster": "korridor"},
    },
}


def beskriv(har):
    rum = rummen[har]
    dorrar = ", ".join(rum["utgångar"])
    print(rum["beskrivning"], "Dörrar:",
          dorrar + ".")


har = "korridor"
kex_i = "förråd"  # där det ligger
har_kex = False
beskriv(har)
while True:
    kommando = input("> ")
    utgangar = rummen[har]["utgångar"]
    if kommando == "sluta":
        print("Hej då!")
        break
    elif kommando in utgangar:
        har = utgangar[kommando]
        beskriv(har)
    elif kommando == "titta":
        beskriv(har)
    elif kommando == "ta":
        if har == kex_i:
            har_kex = True
            kex_i = ""
            print("Du tar kexet.")
        else:
            print("Det finns inget kex här.")
    elif kommando in ["norr", "söder",
                      "öster", "väster"]:
        print(f"Du kan inte gå åt {kommando}.")
    else:
        print("Förlåt, det förstår jag inte.")
    if har == "sal 14" and har_kex:
        print("Option äter upp kexet.",
              "Du vann!")
        break
