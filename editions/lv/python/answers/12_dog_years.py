# Suņa gadi: input vienmēr dod tekstu,
# tāpēc vecums ar int() kļūst par skaitli.
vards = input("Suņa vārds? ")
vecums = int(input("Vecums? "))

print(vards + ":", vecums, "cilvēka gadi,",
      vecums * 7, "suņa gadi.")
print("Nākamgad:", (vecums + 1) * 7)
