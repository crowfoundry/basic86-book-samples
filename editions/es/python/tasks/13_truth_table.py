# RETO: La tabla de verdad
# PUNTOS: 10
# LIBRO: 13
# OBJETIVO: Imprime la tabla de verdad de and y or para las cuatro parejas de True
# y False, en columnas alineadas. Usa str() antes de rellenar:
# f"{str(a):<6}", porque un bool rellenado directamente sale como 1 o 0.
# ESPERADO:
# a     b     and   or
# True  True  True  True
# True  False False True
# False True  False True
# False False False False
# FIN
# La tabla de verdad de and y or
print(f"{'a':<6}{'b':<6}{'and':<6}or")
a = True
b = True
pareja = f"{str(a):<6}{str(b):<6}"
print(pareja + f"{str(a and b):<6}{a or b}")
# POR HACER: las otras tres parejas.
