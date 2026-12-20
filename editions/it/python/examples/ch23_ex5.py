sciarpa = ["verde", "bianco",
           "verde", "bianco"]
sciarpa[1] = "arancione"
print(sciarpa)
print("Disfatto:", sciarpa.pop())
sciarpa.insert(0, "bianco")
sciarpa.remove("arancione")
print(sciarpa)
