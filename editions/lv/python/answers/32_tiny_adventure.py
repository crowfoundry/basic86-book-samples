# Mazs piedzīvojums: telpu vārdnīca, katrai
# telpai apraksts un izeju vārdnīca.
istabas = {
    "gaitenis": {
        "apraksts": "Tu esi gaitenī.",
        "izejas": {"ziemeļi": "bibliotēka",
                   "austrumi": "14. kabinets"},
    },
    "bibliotēka": {
        "apraksts": "Tu esi bibliotēkā.",
        "izejas": {"dienvidi": "gaitenis",
                   "austrumi": "noliktava"},
    },
    "noliktava": {
        "apraksts": "Tu esi noliktavā.",
        "izejas": {"rietumi": "bibliotēka"},
    },
    "14. kabinets": {
        "apraksts": "Tu esi 14. kabinetā.",
        "izejas": {"rietumi": "gaitenis"},
    },
}


def aprakstit(seit):
    istaba = istabas[seit]
    durvis = ", ".join(istaba["izejas"])
    print(istaba["apraksts"], "Durvis:",
          durvis + ".")


seit = "gaitenis"
cepuma_vieta = "noliktava"  # kur tas guļ
ir_cepums = False
aprakstit(seit)
while True:
    komanda = input("> ")
    izejas = istabas[seit]["izejas"]
    if komanda == "beigt":
        print("Atā!")
        break
    elif komanda in izejas:
        seit = izejas[komanda]
        aprakstit(seit)
    elif komanda == "skaties":
        aprakstit(seit)
    elif komanda == "ņem":
        if seit == cepuma_vieta:
            ir_cepums = True
            cepuma_vieta = ""
            print("Tu paņem cepumu.")
        else:
            print("Te cepuma nav.")
    elif komanda in ["ziemeļi", "dienvidi",
                     "austrumi", "rietumi"]:
        print("Durvju nav:", komanda + ".")
    else:
        print("Atvaino, es nesaprotu.")
    if seit == "14. kabinets" and ir_cepums:
        print("Opcija apēd cepumu.",
              "Tu uzvarēji!")
        break
