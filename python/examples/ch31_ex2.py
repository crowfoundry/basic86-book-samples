class Member:
    def __init__(self, name):
        self.name = name
        self.solved = []

    def solve(self, points):
        self.solved.append(points)

    def total(self):
        return sum(self.solved)

edgar = Member("Edgar")
edgar.solve(10)
edgar.solve(15)
print(edgar.name, edgar.total(), "points")
