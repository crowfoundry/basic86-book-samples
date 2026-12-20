# Ziņu lapas automāts: iekšā pulciņa
# iezīmēšana, ārā HTML.
rindkopa = []  # atvērtās rindkopas rindas
punkti = []    # atvērtā saraksta punkti


def aizsargat(teksts):
    # vispirms &, citādi &lt; kļūst &amp;lt;
    teksts = teksts.replace("&", "&amp;")
    teksts = teksts.replace("<", "&lt;")
    return teksts.replace(">", "&gt;")


def trekns(teksts):
    # trekns ir starp 1. un 2. *,
    # starp 3. un 4. un tā tālāk
    dalas = teksts.split("*")
    rezultats = dalas[0]
    for i in range(1, len(dalas)):
        birka = "<b>" if i % 2 == 1 else "</b>"
        rezultats += birka + dalas[i]
    return rezultats


def formatet(teksts):
    return trekns(aizsargat(teksts))


def aizvert():
    """Pabeidz rindkopu vai sarakstu."""
    if len(rindkopa) > 0:
        teksts = formatet(" ".join(rindkopa))
        print(f"<p>{teksts}</p>")
        rindkopa.clear()  # tas pats saraksts
    if len(punkti) > 0:
        print("<ul>")
        for punkts in punkti:
            teksts = formatet(punkts)
            print(f"  <li>{teksts}</li>")
        print("</ul>")
        punkti.clear()


while True:
    try:
        rindina = input()
    except EOFError:
        break
    if rindina == "":
        aizvert()
    elif rindina.startswith("# "):
        aizvert()
        teksts = formatet(rindina[2:])
        print(f"<h1>{teksts}</h1>")
    elif rindina.startswith("## "):
        aizvert()
        teksts = formatet(rindina[3:])
        print(f"<h2>{teksts}</h2>")
    elif rindina.startswith("- "):
        if len(rindkopa) > 0:
            aizvert()
        punkti.append(rindina[2:])
    else:
        if len(punkti) > 0:
            aizvert()
        rindkopa.append(rindina)
aizvert()  # teksts var beigties saraksta iekšā
