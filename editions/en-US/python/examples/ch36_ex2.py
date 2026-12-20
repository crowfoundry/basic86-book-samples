def average(marks):
    return sum(marks) / len(marks)

def test_average():
    assert average([4, 6]) == 5
    assert average([1, 2]) == 1.5
    assert average([7]) == 7
    assert average([]) is None
    print("average: all tests passed")

test_average()
