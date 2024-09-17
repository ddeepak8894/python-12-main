
from myapp.geometry2d import Square
from pytest import fixture


@fixture()
def my_sqr():
    s = Square(5)
    return s


def test_calc_area(my_sqr):
    expected = 5 * 5
    actual = my_sqr.calc_area()
    assert expected == actual


def test_calc_peri(my_sqr):
    expected = 4 * 5
    actual = my_sqr.calc_peri()
    assert expected == actual

