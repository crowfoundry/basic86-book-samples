# Samainīšanās vietām Python veidā.
kreisais = "Pija"
labais = "Edgars"
print("Pirms:", kreisais, "|", labais)
# abas labās puses vērtības nolasa vispirms,
# tad abas birkas pārceļas reizē
kreisais, labais = labais, kreisais
print("Pēc:", kreisais, "|", labais)

pirmais = "Līna"
otrais = "Benijs"
tresais = "Opcija"
print("Vietas:", pirmais + ",", otrais + ",",
      tresais)
# tā pati ideja ar trim vārdiem
pirmais, otrais, tresais = (otrais, tresais,
                             pirmais)
print("Pārbīdītas:", pirmais + ",",
      otrais + ",", tresais)
