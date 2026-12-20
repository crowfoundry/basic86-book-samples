# MISSIONE: Biglietti di auguri
# PUNTI: 10
# LIBRO: 22
# OBIETTIVO: Scrivi scheda(nome, mittente="il club", larghezza=24) che stampa un
# biglietto incorniciato con tre righe centrate. Chiamala in tre modi:
# solo con un nome, con mittente= e con larghezza=.
# ATTESO:
# +----------------------+
# |     Tanti auguri     |
# |        Lina!         |
# |    Firma: il club    |
# +----------------------+
# +----------------------+
# |     Tanti auguri     |
# |       Option!        |
# |     Firma: Edgar     |
# +----------------------+
# +--------------+
# | Tanti auguri |
# |     Pia!     |
# |Firma: il club|
# +--------------+
# FINE
# Biglietti di auguri
def scheda(nome):
    # TODO: aggiungi mittente e larghezza con dei
    # valori predefiniti, e centra le tre righe.
    print("+----------------------+")
    print("|" + "Tanti auguri" + "|")
    print("|" + nome + "!" + "|")
    print("|" + "Firma: il club" + "|")
    print("+----------------------+")


scheda("Lina")
# TODO: un biglietto per Option da parte di
# Edgar, e uno per Pia largo 16.
