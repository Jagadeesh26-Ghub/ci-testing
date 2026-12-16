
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