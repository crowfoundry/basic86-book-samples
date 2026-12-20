# UZDEVUMS: Mazs piedzīvojums
# PUNKTI: 20
# GRĀMATA: 25
# MĒRĶIS: Uztaisi teksta piedzīvojumu no telpu vārdnīcas. Katrai telpai ir
# apraksts un izejas (vārdnīca no virziena uz telpu). Lasi komandas līdz
# `beigt`: virziens tevi pārvieto, ja tur ir izeja, `skaties` atkārto
# aprakstu, `ņem` paceļ cepumu, ja tas ir šeit, bet uz nezināmām
# komandām atbildi pieklājīgi. Ja ar cepumu atrodi Opciju 14. kabinetā,
# spēle beidzas.
# IEVADE:
# rietumi
# ziemeļi
# austrumi
# ņem
# skaties
# rietumi
# dienvidi
# austrumi
# beigt
# BEIGAS
# SAGAIDĀMS:
# Tu esi gaitenī. Durvis: ziemeļi, austrumi.
# > Durvju nav: rietumi.
# > Tu esi bibliotēkā. Durvis: dienvidi, austrumi.
# > Tu esi noliktavā. Durvis: rietumi.
# > Tu paņem cepumu.
# > Tu esi noliktavā. Durvis: rietumi.
# > Tu esi bibliotēkā. Durvis: dienvidi, austrumi.
# > Tu esi gaitenī. Durvis: ziemeļi, austrumi.
# > Tu esi 14. kabinetā. Durvis: rietumi.
# Opcija apēd cepumu. Tu uzvarēji!
# BEIGAS
# Mazs piedzīvojums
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

seit = "gaitenis"
ir_cepums = False  # cepums ir noliktavā
istaba = istabas[seit]
print(istaba["apraksts"], "Durvis:",
      ", ".join(istaba["izejas"]) + ".")
# TODO: lasi komandas ar input("> ") līdz beigt:
# virzieni, skaties, ņem un pieklājīga atbilde
# uz visu pārējo. Opcija 14. kabinetā + cepums
# = uzvara.
