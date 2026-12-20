# Che cosa mi metto? Prima i vestiti,
# poi una domanda separata sulla pioggia.
temperatura = int(input())
piove = input() == "sì"

if temperatura < 5:
    consiglio = "cappotto"
elif temperatura < 13:
    consiglio = "giacca"
else:
    consiglio = "maglietta"

if piove:
    consiglio = consiglio + " e ombrello"

tempo = "pioggia" if piove else "asciutto"
print(f"{temperatura} gradi, {tempo}:",
      consiglio + ".")
