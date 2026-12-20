class Mitglied:
    def __init__(self, name):
        self.name = name
        self.geloest = []

    def loesen(self, punkte):
        self.geloest.append(punkte)

    def summe(self):
        return sum(self.geloest)

edgar = Mitglied("Edgar")
edgar.loesen(10)
edgar.loesen(15)
print(edgar.name, edgar.summe(), "Punkte")
