multipli = 0
for n in range(1, 101):
    if n % 7 == 0:
        multipli += 1
print("Multipli di 7:", multipli)
for sasso in range(6, 0, -1):
    if sasso == 4:
        continue
    print(sasso, end=" ")
print("A casa!")
