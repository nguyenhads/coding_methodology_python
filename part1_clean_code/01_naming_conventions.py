# Part 1 — Clean Code & PEP-8
# Demo: Naming Conventions (Slide 5)

# ─── BAD: tên mơ hồ ─────────────────────────────────────────────────────────

d = 86400
x = 3
y = 0.9


def calc(a, b):
    return a * b


def proc(d, t):
    x = d["p"] * d["q"]
    if t == 1:
        x = x * 0.9
    return x


# ─── GOOD: tên có ý nghĩa ────────────────────────────────────────────────────

SECONDS_PER_DAY = 86400
MAX_RETRY = 3
MEMBER_DISCOUNT_RATE = 0.9


def calculate_discount(price: float, rate: float) -> float:
    return price * (1 - rate)


def calculate_order_total(order: dict, discount_type: str) -> float:
    """Tính tổng tiền đơn hàng sau khi áp dụng discount."""
    subtotal = order["price"] * order["quantity"]
    if discount_type == "member":
        return subtotal * MEMBER_DISCOUNT_RATE
    return subtotal


# ─── Naming Rules ────────────────────────────────────────────────────────────

user_name = "Alice"  # biến, hàm: snake_case
MAX_CONNECTIONS = 100  # hằng số: UPPER_CASE


class UserAccount:  # class: PascalCase
    pass


class HttpApiClient:  # class: PascalCase (không HTTPAPIClient)
    pass


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    order = {"price": 100_000, "quantity": 2}

    total_normal = calculate_order_total(order, discount_type="guest")
    total_member = calculate_order_total(order, discount_type="member")

    print(f"Khách thường: {total_normal:,.0f} VND")
    print(f"Thành viên:   {total_member:,.0f} VND")
    print(f"1 ngày có:    {SECONDS_PER_DAY:,} giây")
