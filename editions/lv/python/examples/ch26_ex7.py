atzimes = [7, 9, 6, 10, 8]
dubultoti = [m * 2 for m in atzimes]
para = [m for m in atzimes if m % 2 == 0]
print(dubultoti, para)
vardi = ["Pija", "Edgars", "Kriss"]
print({vards: len(vards) for vards in vardi})
print(sum(len(n) for n in vardi), "krelles")
print(any(m == 10 for m in atzimes),
      all(m >= 6 for m in atzimes))
