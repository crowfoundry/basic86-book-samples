# Scambiarsi di posto, alla maniera di Python.
sinistra = "Pia"
destra = "Edgar"
print("Prima:", sinistra, "|", destra)
# prima si leggono tutti e due i valori a
# destra, poi le due etichette si spostano
sinistra, destra = destra, sinistra
print("Dopo:", sinistra, "|", destra)

primo = "Lina"
secondo = "Benny"
terzo = "Option"
print("Posti:", primo + ",", secondo + ",",
      terzo)
# la stessa idea con tre nomi
primo, secondo, terzo = secondo, terzo, primo
print("Ruotati:", primo + ",", secondo + ",",
      terzo)
