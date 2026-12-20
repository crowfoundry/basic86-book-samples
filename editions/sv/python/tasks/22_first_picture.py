# UPPGIFT: Första bilden
# POÄNG: 10
# BOK: 18
# MÅL: Rita ett hus: grön mark, ett vitt hus, ett orange tak, en orange sol
# och ordet HEM. Skriv ut Bilden är klar. till sist.
# FÖRVÄNTAT:
# Bilden är klar.
# SLUT
# Ett hus med en sol
import zm801

zm801.screen()
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# TODO: taket, från (55, 50) upp till (75, 30)
# och ner till (95, 50); solen vid (130, 20)
# med radien 10; HEM vid (63, 62) i svart.
