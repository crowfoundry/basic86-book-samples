plaukti = {"Pikseļu māksla": 7, "Adīšana": 3,
           "Bākas kaķis": 12}
plaukti["Pūķi"] = 9
plaukti["Pikseļu māksla"] = 2
del plaukti["Bākas kaķis"]
for nosaukums, plaukts in plaukti.items():
    print(f"{nosaukums:<16}plaukts {plaukts}")
