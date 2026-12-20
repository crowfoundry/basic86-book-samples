# UZDEVUMS: Ziņu lapas automāts
# PUNKTI: 20
# GRĀMATA: 39
# MĒRĶIS: Pārtulko pulciņa iezīmēšanu HTML valodā. Rinda, kas sākas ar „# ”, ir
# `<h1>`, ar „## ” --- `<h2>`, rindas ar „- ” veido vienu `<ul>` ar
# `<li>` punktiem, bet citas rindas savieno vienā `<p>` līdz tukšai
# rindai. `*vārds*` kļūst par `<b>vārds</b>`, bet `&`, `<`, `>` kļūst
# par `&amp;`, `&lt;`, `&gt;`. Lasi, līdz ievade beidzas.
# IEVADE:
# # Pulciņa ziņas
#
# ZM-801 tagad prot *zīmēt*.
# Nāc ceturtdien.
#
# ## Paņem līdzi
# - dzija
# - rūtiņu papīrs
# - cepumi Opcijai
#
# Tēja & cepumi <pēc> pulciņa.
# BEIGAS
# SAGAIDĀMS:
# <h1>Pulciņa ziņas</h1>
# <p>ZM-801 tagad prot <b>zīmēt</b>. Nāc ceturtdien.</p>
# <h2>Paņem līdzi</h2>
# <ul>
#   <li>dzija</li>
#   <li>rūtiņu papīrs</li>
#   <li>cepumi Opcijai</li>
# </ul>
# <p>Tēja &amp; cepumi &lt;pēc&gt; pulciņa.</p>
# BEIGAS
# Ziņu lapas automāts
while True:
    try:
        rindina = input()
    except EOFError:
        break
    if rindina.startswith("# "):
        print(f"<h1>{rindina[2:]}</h1>")
    # TODO: ## virsraksti, saraksti, rindkopas līdz
    # tukšai rindai, *trekns* un & < >.
