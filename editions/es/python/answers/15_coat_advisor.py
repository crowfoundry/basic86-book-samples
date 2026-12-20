# El consejero de abrigos: primero la ropa,
# luego otra pregunta aparte sobre la lluvia.
temperatura = int(input())
llueve = input() == "sí"

if temperatura < 5:
    consejo = "abrigo de invierno"
elif temperatura < 13:
    consejo = "chaqueta"
else:
    consejo = "camiseta"

if llueve:
    consejo = consejo + " y paraguas"

tiempo = "lluvia" if llueve else "seco"
print(f"{temperatura} grados, {tiempo}:",
      consejo + ".")
