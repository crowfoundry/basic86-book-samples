# Līnas viktorīna: divi saraksti, kas
# sakrīt pēc vietas.
jautajumi = ["3 + 4", "2 x 5",
             "10 - 7", "6 + 6"]
atbildes = [7, 10, 3, 12]

punkti = 0
for i in range(len(jautajumi)):
    minejums = int(input(jautajumi[i] + " = "))
    if minejums == atbildes[i]:
        print("Pareizi!")
        punkti = punkti + 1
    else:
        pareizi = atbildes[i]
        print(f"Nepareizi, tas ir {pareizi}.")
print(f"Punkti: {punkti} no {len(jautajumi)}")
