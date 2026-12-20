try:
    cena = int(rindina)
except ValueError as e:
    print("Nav cena:", e)
finally:
    print("Vienmēr")
raise ValueError("cepumu nevar būt mazāk par 0")
assert videjais([7]) == 7, "viena atzīme"
