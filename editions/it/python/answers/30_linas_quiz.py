# Il quiz di Lina: due liste che vanno
# d'accordo per posizione.
domande = ["3 + 4", "2 x 5",
           "10 - 7", "6 + 6"]
risposte = [7, 10, 3, 12]

punteggio = 0
for i in range(len(domande)):
    tentativo = int(input(domande[i] + " = "))
    if tentativo == risposte[i]:
        print("Giusto!")
        punteggio = punteggio + 1
    else:
        print(f"Sbagliato, fa {risposte[i]}.")
print(f"Punteggio: {punteggio} su",
      len(domande))
