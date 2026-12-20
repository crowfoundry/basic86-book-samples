# Filmas taimeris: sekundes stundās, min un s.
filma = 7385

print("Viena filma:", filma, "s")
stundas, atlikums = divmod(filma, 3600)
minutes, sekundes = divmod(atlikums, 60)
print("Tas ir", stundas, "h", minutes, "min",
      sekundes, "s")

tris = filma * 3
print("Trīs filmas:", tris, "s")
stundas, atlikums = divmod(tris, 3600)
minutes, sekundes = divmod(atlikums, 60)
print("Tas ir", stundas, "h", minutes, "min",
      sekundes, "s")
