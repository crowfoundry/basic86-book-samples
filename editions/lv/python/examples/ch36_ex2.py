def videjais(atzimes):
    return sum(atzimes) / len(atzimes)

def test_videjais():
    assert videjais([4, 6]) == 5
    assert videjais([1, 2]) == 1.5
    assert videjais([7]) == 7
    assert videjais([]) is None
    print("videjais: visi testi izturēti")

test_videjais()
