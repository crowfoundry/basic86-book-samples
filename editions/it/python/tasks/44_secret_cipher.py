# MISSIONE: Il cifrario segreto
# PUNTI: 15
# LIBRO: 36
# OBIETTIVO: Scrivi sposta(testo, k) per spostare le lettere minuscole dalla a alla
# z. Dopo la z riparti dalla a. Usa quattro assert: controlla una parola
# nota, il passaggio da z ad a, uno spazio e il ritorno al testo di
# partenza. Poi decifra il biglietto del Compilatore con uno spostamento
# di −3.
# ATTESO:
# Tutti e 4 i controlli superati.
# il bollitore resta vietato
# FINE
# Il cifrario segreto
def sposta(testo, k):
    """Sposta ogni lettera dalla a alla z di k."""
    risultato = ""
    for ch in testo:
        # TODO: fai il giro dalla z alla a, e lascia
        # stare ciò che è fuori dalla a alla z.
        risultato += chr(ord(ch) + k)
    return risultato


assert sposta("abc", 1) == "bcd", "parola nota"
assert sposta("xyz", 3) == "abc", "il giro"
# TODO: altri due assert, poi stampa il messaggio.
nota = "lo eroolwruh uhvwd ylhwdwr"
print(sposta(nota, -3))
