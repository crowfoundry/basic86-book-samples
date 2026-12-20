def adivinar(bajo, alto, secreto, veces=1):
    medio = (bajo + alto) // 2
    print(f"Intento {veces}: ¿{medio}?",
          end=" ")
    if medio == secreto:
        print("¡Sí!")
        return veces
    if medio < secreto:
        print("Mayor.")
        return adivinar(medio + 1, alto,
                        secreto, veces + 1)
    print("Menor.")
    return adivinar(bajo, medio - 1,
                    secreto, veces + 1)

intentos = adivinar(1, 100, 37)
print("Encontrado en", intentos, "intentos")
