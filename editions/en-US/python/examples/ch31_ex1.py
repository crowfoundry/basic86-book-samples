class Member:
    def __init__(self, name):
        self.name = name
        self.points = 0

pia = Member("Pia")
edgar = Member("Edgar")
edgar.points = 15
print(pia.name, pia.points)
print(edgar.name, edgar.points)
