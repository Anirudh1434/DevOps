from calc import add

def test_add_positive_numbers():
    assert add(10, 5) == 15


def test_add_negative_number():
    assert add(10, -5) == 5