class Mitglied:
    def __init__(self, name):
        self.name = name
        self.punkte = 0

pia = Mitglied("Pia")
edgar = Mitglied("Edgar")
edgar.punkte = 15
print(pia.name, pia.punkte)
print(edgar.name, edgar.punkte)
