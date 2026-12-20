teksts = "Kabinets 14 vaļā no 4"
patskani = 0
cipari = ""
for ch in teksts.lower():
    if ch in "aāeēiīouū":
        patskani += 1
    elif ch.isdigit():
        cipari = cipari + ch
print("Patskaņi:", patskani, "cipari:", cipari)
print("Kabinets".isalpha(), "14".isdigit())
