def promedio(notas):
    return sum(notas) // len(notas)

assert promedio([4, 6]) == 5, "4 y 6"
assert promedio([9]) == 9, "solo 9"
assert promedio([1, 2]) == 1.5, "1 y 2"
print("Todas las comprobaciones bien.")
