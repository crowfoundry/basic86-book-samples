text = "Raum 14 geht um 4 auf"
vokale = 0
ziffern = ""
for z in text.lower():
    if z in "aeiou":
        vokale += 1
    elif z.isdigit():
        ziffern = ziffern + z
print("Vokale:", vokale, "Ziffern:", ziffern)
print("Raum".isalpha(), "14".isdigit())
