from calculator import Calculator
def test_add():
    print("running addition test")
    calc = Calculator()
    assert calc.add(10,5)==15