rummen = {
    "korridor": {"norr": "bibliotek"},
    "bibliotek": {"söder": "korridor",
                  "öster": "förråd"},
    "förråd": {"väster": "bibliotek"},
}
har = "korridor"
while True:
    print("Du är här:", har + ".")
    kommando = input("> ")
    if kommando == "stopp":
        break
    dorrar = rummen[har]
    if kommando in dorrar:
        har = dorrar[kommando]
    else:
        print("Ingen dörr åt", kommando + ".")
