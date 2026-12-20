def aizsargat(teksts):
    teksts = teksts.replace("&", "&amp;")
    teksts = teksts.replace("<", "&lt;")
    return teksts.replace(">", "&gt;")

def trekns(teksts):
    dalas = teksts.split("*")
    rezultats = dalas[0]
    for i in range(1, len(dalas)):
        birka = "<b>" if i % 2 == 1 else "</b>"
        rezultats += birka + dalas[i]
    return rezultats

saraksta = False
while True:
    try:
        rindina = input()
    except EOFError:
        break
    teksts = trekns(aizsargat(rindina))
    if rindina.startswith("- "):
        if not saraksta:
            print("<ul>")
            saraksta = True
        print(f"  <li>{teksts[2:]}</li>")
        continue
    if saraksta:
        print("</ul>")
        saraksta = False
    if rindina.startswith("# "):
        print(f"<h1>{teksts[2:]}</h1>")
    elif rindina != "":
        print(f"<p>{teksts}</p>")
