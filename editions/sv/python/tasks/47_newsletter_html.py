# UPPGIFT: Nyhetsbrevsmaskinen
# POÄNG: 20
# BOK: 39
# MÅL: Översätt Klubbmärkning till HTML. En rad som börjar med "# " är <h1>,
# "## " är <h2>, rader med "- " blir en <ul> med <li>-saker, och andra
# rader sätts ihop till ett <p> fram till en tom rad. *ord* blir
# <b>ord</b>, och & < > blir &amp; &lt; &gt;. Läs tills indatan tar
# slut.
# INDATA:
# # Klubbnyheter
#
# ZM-801 kan *rita* nu.
# Kom på torsdag.
#
# ## Ta med
# - garn
# - rutpapper
# - kex till Option
#
# Te & kex <efter> klubben.
# SLUT
# FÖRVÄNTAT:
# <h1>Klubbnyheter</h1>
# <p>ZM-801 kan <b>rita</b> nu. Kom på torsdag.</p>
# <h2>Ta med</h2>
# <ul>
#   <li>garn</li>
#   <li>rutpapper</li>
#   <li>kex till Option</li>
# </ul>
# <p>Te &amp; kex &lt;efter&gt; klubben.</p>
# SLUT
# Nyhetsbrevsmaskinen
while True:
    try:
        textrad = input()
    except EOFError:
        break
    if textrad.startswith("# "):
        print(f"<h1>{textrad[2:]}</h1>")
    # TODO: ##-rubriker, listor, stycken som sätts
    # ihop fram till en tom rad, *fetstil*, och
    # & < >.
