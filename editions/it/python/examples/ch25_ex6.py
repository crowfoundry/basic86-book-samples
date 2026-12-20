stanze = {
    "corridoio": {"nord": "biblioteca"},
    "biblioteca": {"sud": "corridoio",
                   "est": "ripostiglio"},
    "ripostiglio": {"ovest": "biblioteca"},
}
qui = "corridoio"
while True:
    print("Sei in", qui + ".")
    comando = input("> ")
    if comando == "stop":
        break
    porte = stanze[qui]
    if comando in porte:
        qui = porte[comando]
    else:
        print("Nessuna porta a", comando + ".")
