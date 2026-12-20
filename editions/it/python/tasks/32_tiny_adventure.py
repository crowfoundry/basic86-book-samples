# MISSIONE: Una piccola avventura
# PUNTI: 20
# LIBRO: 25
# OBIETTIVO: Crea un'avventura testuale da un dict di stanze. Ogni stanza ha una
# descrizione e le sue uscite (un dict da direzione a stanza). Leggi i
# comandi fino a esci: una direzione ti sposta se c'è un'uscita, guarda
# ripete la descrizione, prendi raccoglie il biscotto se è lì, e ai
# comandi sconosciuti si risponde con educazione. Trovare Option
# nell'aula 14 con il biscotto finisce il gioco.
# INPUT:
# ovest
# nord
# est
# prendi
# guarda
# ovest
# sud
# est
# esci
# FINE
# ATTESO:
# Sei in corridoio. Porte: nord, est.
# > Non puoi andare a ovest.
# > Sei in biblioteca. Porte: sud, est.
# > Sei nel ripostiglio. Porte: ovest.
# > Prendi il biscotto.
# > Sei nel ripostiglio. Porte: ovest.
# > Sei in biblioteca. Porte: sud, est.
# > Sei in corridoio. Porte: nord, est.
# > Sei nell'aula 14. Porte: ovest.
# Option mangia il biscotto. Hai vinto!
# FINE
# Una piccola avventura
stanze = {
    "corridoio": {
        "descrizione": "Sei in corridoio.",
        "uscite": {"nord": "biblioteca", "est": "aula 14"},
    },
    "biblioteca": {
        "descrizione": "Sei in biblioteca.",
        "uscite": {"sud": "corridoio", "est": "ripostiglio"},
    },
    "ripostiglio": {
        "descrizione": "Sei nel ripostiglio.",
        "uscite": {"ovest": "biblioteca"},
    },
    "aula 14": {
        "descrizione": "Sei nell'aula 14.",
        "uscite": {"ovest": "corridoio"},
    },
}

qui = "corridoio"
ha_biscotto = False  # il biscotto è nel ripostiglio
stanza = stanze[qui]
print(stanza["descrizione"], "Porte:", ", ".join(stanza["uscite"]) + ".")
# TODO: leggi i comandi con input("> ") fino a
# esci: direzioni, guarda, prendi, e una risposta
# educata per tutto il resto. Option nell'aula 14
# + biscotto = vittoria.
