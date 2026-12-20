def medel(betyg):
    return sum(betyg) / len(betyg)

def testa_medel():
    assert medel([4, 6]) == 5
    assert medel([1, 2]) == 1.5
    assert medel([7]) == 7
    assert medel([]) is None
    print("medel: alla tester gick igenom")

testa_medel()
