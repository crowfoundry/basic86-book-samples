def moyenne(notes):
    return sum(notes) / len(notes)

def tester_moyenne():
    assert moyenne([4, 6]) == 5
    assert moyenne([1, 2]) == 1.5
    assert moyenne([7]) == 7
    assert moyenne([]) is None
    print("moyenne : tous les tests passent")

tester_moyenne()
