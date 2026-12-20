def ropa(text):
    return text.upper() + "!"

sag = ropa
print(sag("nästa tack"))
for jobb in [ropa, len]:
    print(jobb("Sal 14"))
