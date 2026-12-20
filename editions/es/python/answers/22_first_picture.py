# Una casa con tejado, un sol y un letrero.
import zm801

zm801.screen()  # 160 x 100, todo negro
# y crece hacia abajo: el suelo está abajo,
# así que tiene una y grande
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# el tejado: dos líneas que se juntan en
# (75, 30)
zm801.line(55, 50, 75, 30, 6)
zm801.line(75, 30, 95, 50, 6)
zm801.circle(130, 20, 10, 6, fill=True)
zm801.text(59, 62, "CASA", 0)
print("Dibujo terminado.")
