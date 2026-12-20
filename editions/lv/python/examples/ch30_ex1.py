def kliegt(teksts):
    return teksts.upper() + "!"

saki = kliegt
print(saki("nākamais, lūdzu"))
for darbs in [kliegt, len]:
    print(darbs("14. kabinets"))
