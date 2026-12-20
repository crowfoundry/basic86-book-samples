# Options etikett: varje värde och dess sort.
namn = "Option"
alder = 4
vikt = 7.5
snall_hund = True

print("Namn:", namn,
      "(" + type(namn).__name__ + ")")
print("Ålder:", alder,
      "(" + type(alder).__name__ + ")")
print("Vikt:", vikt,
      "(" + type(vikt).__name__ + ")")
print("Snäll hund:", snall_hund,
      "(" + type(snall_hund).__name__ + ")")

# skriven som text: gör den till ett tal först
alder_text = "4"
print("Ålder nästa år:", int(alder_text) + 1)
