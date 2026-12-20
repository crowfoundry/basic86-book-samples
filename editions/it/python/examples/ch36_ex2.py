def media(voti):
    return sum(voti) / len(voti)

def test_media():
    assert media([4, 6]) == 5
    assert media([1, 2]) == 1.5
    assert media([7]) == 7
    assert media([]) is None
    print("media: tutti i test superati")

test_media()
