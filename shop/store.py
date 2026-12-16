from shop.pricing import line_total


class OrderStore:
    def __init__(self):
        self.orders = {}
        self.next_id = 1

    def place_order(self, unit_cents, qty, tax_class="standard"):
        order = {
            "id": self.next_id,
            "unit_cents": unit_cents,
            "qty": qty,
            "total_cents": line_total(unit_cents, qty, tax_class),
            "status": "created"
        }

        self.orders[self.next_id] = order
        self.next_id += 1

        return order

    def get_order(self, order_id):
        if order_id not in self.orders:
            raise KeyError("order not found")

        return self.orders[order_id]

    def refund_order(self, order_id):
        if order_id not in self.orders:
            raise KeyError("order not found")

        self.orders[order_id]["status"] = "refunded"
        return self.orders[order_id]