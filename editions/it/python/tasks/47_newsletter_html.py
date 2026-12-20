# MISSIONE: La macchina del giornalino
# PUNTI: 20
# LIBRO: 39
# OBIETTIVO: Traduci il Club Markup in HTML. Una riga che comincia con "# " è <h1>,
# "## " è <h2>, le righe con "- " fanno un <ul> con le voci <li>, e le
# altre righe vengono unite in un <p> fino a una riga vuota. *parola*
# diventa <b>parola</b>, e & < > diventano &amp; &lt; &gt;. Leggi finché
# l'input non finisce.
# INPUT:
# # Notizie del club
#
# Lo ZM-801 adesso sa *disegnare*.
# Vieni giovedì.
#
# ## Porta
# - filato
# - carta quadrettata
# - biscotti per Option
#
# Tè & biscotti <dopo> il club.
# FINE
# ATTESO:
# <h1>Notizie del club</h1>
# <p>Lo ZM-801 adesso sa <b>disegnare</b>. Vieni giovedì.</p>
# <h2>Porta</h2>
# <ul>
#   <li>filato</li>
#   <li>carta quadrettata</li>
#   <li>biscotti per Option</li>
# </ul>
# <p>Tè &amp; biscotti &lt;dopo&gt; il club.</p>
# FINE
# La macchina del giornalino
while True:
    try:
        riga = input()
    except EOFError:
        break
    if riga.startswith("# "):
        print(f"<h1>{riga[2:]}</h1>")
    # TODO: titoli ##, elenchi, paragrafi uniti fino
    # a una riga vuota, *grassetto*, e & < >.
