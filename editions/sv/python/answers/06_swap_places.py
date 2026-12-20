# Byta plats, på Python-sättet.
vanster = "Pia"
hoger = "Edgar"
print("Före:", vanster, "|", hoger)
# båda värdena till höger läses först,
# sedan flyttas båda lapparna på en gång
vanster, hoger = hoger, vanster
print("Efter:", vanster, "|", hoger)

forsta = "Lina"
andra = "Benny"
tredje = "Option"
print("Platser:", forsta + ",", andra + ",",
      tredje)
# samma idé med tre namn
forsta, andra, tredje = andra, tredje, forsta
print("Flyttade:", forsta + ",", andra + ",",
      tredje)
