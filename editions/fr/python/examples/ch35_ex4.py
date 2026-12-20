def deviner(bas, haut, secret, essais=1):
    milieu = (bas + haut) // 2
    print(f"Essai {essais} : {milieu} ?",
          end=" ")
    if milieu == secret:
        print("Oui !")
        return essais
    if milieu < secret:
        print("Plus grand.")
        return deviner(milieu + 1, haut,
                       secret, essais + 1)
    print("Plus petit.")
    return deviner(bas, milieu - 1,
                   secret, essais + 1)

n = deviner(1, 100, 37)
print("Trouvé en", n, "essais")
