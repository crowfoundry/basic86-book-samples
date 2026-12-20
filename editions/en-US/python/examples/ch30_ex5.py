racers = [("Pia", 52), ("Edgar", 47),
          ("Lina", 44)]
print(sorted(racers, key=lambda r: r[1]))
racers.sort(key=lambda r: r[0], reverse=True)
print(racers)
