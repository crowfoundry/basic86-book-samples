def suna_gadi(teksts):
    try:
        vecums = int(teksts)
    except ValueError as e:
        print("Nav skaitlis:", e)
    else:
        print(vecums, "ir", vecums * 7,
              "suņa gadi")
    finally:
        print("(jautāja:", repr(teksts) + ")")

suna_gadi("4")
suna_gadi("četri")
