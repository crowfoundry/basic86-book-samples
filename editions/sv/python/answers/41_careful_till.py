# Den noggranna kassan: felaktiga rader
# rapporteras, bra priser läggs ihop.
priser = []
for nummer in range(1, 7):
    textrad = input()
    try:
        pris = int(textrad)
        if pris < 0:
            raise ValueError(
                "negativa priser finns inte")
    except ValueError as e:
        print(f"Rad {nummer}: {repr(textrad)}",
              f"är inget pris ({e})")
    else:
        priser.append(pris)

print(f"{len(priser)} priser,",
      f"summa {sum(priser)} c")
print(f"Dyrast: {max(priser)} c")
