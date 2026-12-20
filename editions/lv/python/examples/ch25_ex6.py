istabas = {
    "gaitenis": {"ziemeļi": "bibliotēka"},
    "bibliotēka": {"dienvidi": "gaitenis",
                   "austrumi": "noliktava"},
    "noliktava": {"rietumi": "bibliotēka"},
}
seit = "gaitenis"
while True:
    print("Tu esi telpā:", seit + ".")
    komanda = input("> ")
    if komanda == "beigt":
        break
    durvis = istabas[seit]
    if komanda in durvis:
        seit = durvis[komanda]
    else:
        print("Tur durvju nav:", komanda + ".")
