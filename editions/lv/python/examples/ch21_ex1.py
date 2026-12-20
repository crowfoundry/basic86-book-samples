def laukums(platums, augstums):
    return platums * augstums

kakis = laukums(8, 8)
print("Kaķis:", kakis)
print(f"Abi: {kakis + laukums(12, 9)} rūtiņas")
