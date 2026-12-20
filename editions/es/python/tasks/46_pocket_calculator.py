# RETO: La calculadora de bolsillo
# PUNTOS: 20
# LIBRO: 38
# OBJETIVO: Lee cuentas hasta que se acabe la entrada. Corta cada una en piezas y
# luego calcúlala con una función por regla: expresion (+ -), termino (*
# /) y factor (número, menos, paréntesis). Avisa de los errores con tu
# propio ErrorCalculo. Escribe los resultados enteros sin .0.
# ENTRADA:
# 2 + 3 * 4
# (2 + 3) * 4
# -3 + 10 / 4
# 100 - 7 * (2 + 3) / 5
# 7 / (2 - 2)
# 2 * (3 + 4
# 3 $ 4
# FIN
# ESPERADO:
# 2 + 3 * 4 = 14
# (2 + 3) * 4 = 20
# -3 + 10 / 4 = -0.5
# 100 - 7 * (2 + 3) / 5 = 93
# 7 / (2 - 2) -> Error: división entre cero
# 2 * (3 + 4 -> Error: falta un )
# 3 $ 4 -> Error: '$' inesperado en la posición 3
# FIN
# Una calculadora de bolsillo
class ErrorCalculo(Exception):
    pass


def piezas(texto):
    """Números y símbolos, sin espacios."""
    # POR HACER: números, + - * / ( ), sáltate los
    # espacios y lanza ErrorCalculo con todo lo
    # demás.
    return texto.split()


while True:
    try:
        linea = input()
    except EOFError:
        break
    # POR HACER: calcula la cuenta con expresion(),
    # termino() y factor(), y captura ErrorCalculo.
    print(linea, "->", piezas(linea))
