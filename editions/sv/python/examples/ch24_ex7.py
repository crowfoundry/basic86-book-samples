text = "Sal 14 öppnar klockan 4"
vokaler = 0
siffror = ""
for tecken in text.lower():
    if tecken in "aeiouyåäö":
        vokaler += 1
    elif tecken.isdigit():
        siffror = siffror + tecken
print("Vokaler:", vokaler, "siffror:", siffror)
print("Sal".isalpha(), "14".isdigit())
