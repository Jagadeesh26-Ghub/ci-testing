
import pytest

from shop.pricing import discount_percent, line_total


@pytest.mark.parametrize(
    "qty, expected",
    [
        (0, 0),
        (4, 0),
        (5, 5),
        (19, 5),
        (20, 10),
        (99, 10),
        (100, 15),
    ],
)
def test_discount_bands(qty, expected):
    assert discount_percent(qty) == expected


def test_negative_quantity():
    with pytest.raises(ValueError):
        discount_percent(-1)


def test_line_total_standard():
    assert line_total(1000, 2) == 2200


def test_line_total_with_discount_and_reduced_tax():
    assert line_total(1000, 5, "reduced") == 4988


def test_unknown_tax_class():
    with pytest.raises(KeyError):
        line_total(1000, 2, "unknown")
