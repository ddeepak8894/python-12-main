import myapp.mymath as mm
import pytest


def test_subtract():
    expected = 15
    actual = mm.subtract(22, 7)
    assert actual == expected


def test_multiply():
    expected = 154
    actual = mm.multiply(22, 7)
    assert actual == expected


def test_divide():
    expected = 6
    actual = mm.divide(24, 4)
    assert actual == expected


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        actual = mm.divide(3, 0)


@pytest.mark.parametrize(argnames=["n1", "n2", "expected"],
                         argvalues=[
                             (22, 7, 29),
                             (10, 0, 10),
                             (-4, -6, -10),
                             (6, -4, 2)
                         ])
def test_add(n1, n2, expected):
    result = mm.add(n1, n2)
    assert result == expected


@pytest.mark.skip("floor_div() is deprecated.")
def test_floor_div():
    expected = 5
    actual = mm.floor_div(23, 4)
    assert actual == expected


@pytest.mark.xfail(reason="scheduled for next release")
def test_modulus():
    expected = 3
    actual = mm.modulus(23, 4)
    assert actual == expected


