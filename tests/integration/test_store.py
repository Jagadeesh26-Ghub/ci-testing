
import pytest

from shop.store import OrderStore


def test_create_order():
    store = OrderStore()

    order = store.place_order(1000, 5)

    assert order["total_cents"] == 5225
    assert order["status"] == "created"


def test_retrieve_order():
    store = OrderStore()

    order = store.place_order(1000, 2)

    saved_order = store.get_order(order["id"])

    assert saved_order["id"] == order["id"]
    assert saved_order["total_cents"] == 2200


def test_refund_order():
    store = OrderStore()

    order = store.place_order(1000, 2)

    refunded = store.refund_order(order["id"])

    assert refunded["status"] == "refunded"


def test_refund_missing_order():
    store = OrderStore()

    with pytest.raises(KeyError):
        store.refund_order(999)

def test_get_missing_order():
    store = OrderStore()

    with pytest.raises(KeyError):
        store.get_order(999)

def test_place_order_rejects_zero_price():
    store = OrderStore()

    with pytest.raises(
        ValueError,
        match="unit price must be greater than zero"
    ):
        store.place_order(unit_cents=0, qty=2)


def test_place_order_rejects_negative_price():
    store = OrderStore()

    with pytest.raises(
        ValueError,
        match="unit price must be greater than zero"
    ):
        store.place_order(unit_cents=-100, qty=2)


def test_place_order_rejects_zero_quantity():
    store = OrderStore()

    with pytest.raises(
        ValueError,
        match="quantity must be greater than zero"
    ):
        store.place_order(unit_cents=1000, qty=0)

def test_temporary_ci_failure():
    assert 1 == 2