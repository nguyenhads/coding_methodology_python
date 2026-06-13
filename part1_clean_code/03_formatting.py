# Part 1 — Clean Code & PEP-8
# Demo: Formatting — Indent, Whitespace, Line Length (Slide 6)

# ─── Indent: 4 spaces (KHÔNG dùng tab) ───────────────────────────────────────


def greet(name: str) -> str:
    if name:
        return f"Hello, {name}!"
    return "Hello!"


# ─── Khoảng trắng quanh phép toán ────────────────────────────────────────────

price = 100_000
discount = 0.1

# Đúng
result = price * (1 - discount)

# Sai (không làm vậy)
# result=price*(1-discount)


# ─── Line length: tối đa 88 ký tự ────────────────────────────────────────────

# Sai: dòng quá dài
# total_discount_amount = calculate_discount(base_price=price, discount_rate=discount, customer_tier="gold", apply_tax=True)

# Đúng: dùng ngoặc để ngắt dòng (không dùng \)
total_discount_amount = calculate_discount(
    base_price=price,
    discount_rate=discount,
    customer_tier="gold",
    apply_tax=True,
)


def calculate_discount(
    base_price: float,
    discount_rate: float,
    customer_tier: str = "standard",
    apply_tax: bool = False,
) -> float:
    """Tính giá sau khi áp dụng discount và thuế."""
    discounted = base_price * (1 - discount_rate)
    if customer_tier == "gold":
        discounted *= 0.95
    if apply_tax:
        discounted *= 1.1
    return round(discounted, 2)


# ─── Blank lines: 2 dòng giữa top-level, 1 dòng trong class ─────────────────


class OrderProcessor:
    def __init__(self, tax_rate: float = 0.1):
        self.tax_rate = tax_rate

    def calculate_total(self, items: list[dict]) -> float:
        subtotal = sum(item["price"] * item["qty"] for item in items)
        return subtotal * (1 + self.tax_rate)

    def format_receipt(self, total: float) -> str:
        return f"Tổng cộng: {total:,.0f} VND"


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print(greet("Alice"))
    print(greet(""))

    final_price = calculate_discount(
        base_price=100_000,
        discount_rate=0.1,
        customer_tier="gold",
        apply_tax=True,
    )
    print(f"Giá sau discount: {final_price:,.2f} VND")

    processor = OrderProcessor(tax_rate=0.08)
    items = [
        {"price": 50_000, "qty": 2},
        {"price": 30_000, "qty": 1},
    ]
    total = processor.calculate_total(items)
    print(processor.format_receipt(total))
