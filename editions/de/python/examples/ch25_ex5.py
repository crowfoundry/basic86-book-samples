stimmen = ["Äpfel", "Brezeln", "Äpfel",
           "Möhren", "Äpfel", "Brezeln"]
anzahl = {}
for snack in stimmen:
    anzahl[snack] = anzahl.get(snack, 0) + 1
print(anzahl)
