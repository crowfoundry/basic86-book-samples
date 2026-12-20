# AUFGABE: Die Clubnachrichten-Maschine
# PUNKTE: 20
# BUCH: 39
# ZIEL: Übersetze Club-Markup in HTML. Eine Zeile, die mit "# " beginnt, wird
# <h1>, "## " wird <h2>, Zeilen mit "- " bilden zusammen ein <ul> mit
# <li>-Einträgen, und andere Zeilen werden bis zu einer Leerzeile zu
# einem <p> verbunden. *wort* wird zu <b>wort</b>, und & < > werden zu
# &amp; &lt; &gt;. Lies, bis die Eingabe endet.
# EINGABE:
# # Clubnachrichten
#
# Der ZM-801 kann jetzt *zeichnen*.
# Komm am Donnerstag.
#
# ## Mitbringen
# - Garn
# - kariertes Papier
# - Kekse für Option
#
# Tee & Kekse <nach> dem Club.
# ENDE
# ERWARTET:
# <h1>Clubnachrichten</h1>
# <p>Der ZM-801 kann jetzt <b>zeichnen</b>. Komm am Donnerstag.</p>
# <h2>Mitbringen</h2>
# <ul>
#   <li>Garn</li>
#   <li>kariertes Papier</li>
#   <li>Kekse für Option</li>
# </ul>
# <p>Tee &amp; Kekse &lt;nach&gt; dem Club.</p>
# ENDE
# Die Clubnachrichten-Maschine
while True:
    try:
        zeile = input()
    except EOFError:
        break
    if zeile.startswith("# "):
        print(f"<h1>{zeile[2:]}</h1>")
    # TODO: ##-Überschriften, Listen, Absätze bis
    # zur Leerzeile, *fett* und & < >.
