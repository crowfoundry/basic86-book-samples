# Una piccola avventura: un dict di stanze,
# ognuna con descrizione e dict di uscite.
stanze = {
    "corridoio": {
        "descrizione":
            "Sei in corridoio.",
        "uscite": {"nord": "biblioteca",
                   "est": "aula 14"},
    },
    "biblioteca": {
        "descrizione":
            "Sei in biblioteca.",
        "uscite": {"sud": "corridoio",
                   "est": "ripostiglio"},
    },
    "ripostiglio": {
        "descrizione":
            "Sei nel ripostiglio.",
        "uscite": {"ovest": "biblioteca"},
    },
    "aula 14": {
        "descrizione":
            "Sei nell'aula 14.",
        "uscite": {"ovest": "corridoio"},
    },
}


def descrivi(qui):
    stanza = stanze[qui]
    porte = ", ".join(stanza["uscite"])
    print(stanza["descrizione"], "Porte:",
          porte + ".")


qui = "corridoio"
biscotto_in = "ripostiglio"  # dove si trova
ha_biscotto = False
descrivi(qui)
while True:
    comando = input("> ")
    uscite = stanze[qui]["uscite"]
    if comando == "esci":
        print("Ciao!")
        break
    elif comando in uscite:
        qui = uscite[comando]
        descrivi(qui)
    elif comando == "guarda":
        descrivi(qui)
    elif comando == "prendi":
        if qui == biscotto_in:
            ha_biscotto = True
            biscotto_in = ""
            print("Prendi il biscotto.")
        else:
            print("Qui non ci sono biscotti.")
    elif comando in ["nord", "sud",
                     "est", "ovest"]:
        print(f"Non puoi andare a {comando}.")
    else:
        print("Scusa, non capisco.")
    if qui == "aula 14" and ha_biscotto:
        print("Option mangia il biscotto.",
              "Hai vinto!")
        break
