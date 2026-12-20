class Membro:
    def __init__(self, nome):
        self.nome = nome
        self.punti = 0

pia = Membro("Pia")
edgar = Membro("Edgar")
edgar.punti = 15
print(pia.nome, pia.punti)
print(edgar.nome, edgar.punti)
