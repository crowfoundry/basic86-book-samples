def jobb(namn, arbete):
    antal = 0
    while True:
        antal += 1
        yield f"{namn} {arbete} {antal}"

jobben = [jobb("Pia", "stickar varv"),
          jobb("Edgar", "ritar pixel"),
          jobb("Lina", "säger igen")]
for varv_nr in range(1, 3):
    print("Varv", varv_nr)
    for j in jobben:
        print("  " + next(j))
