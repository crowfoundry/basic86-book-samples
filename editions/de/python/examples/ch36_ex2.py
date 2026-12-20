def durchschnitt(noten):
    return sum(noten) / len(noten)

def test_durchschnitt():
    assert durchschnitt([4, 6]) == 5
    assert durchschnitt([1, 2]) == 1.5
    assert durchschnitt([7]) == 7
    assert durchschnitt([]) is None
    print("durchschnitt: alle Tests bestanden")

test_durchschnitt()
