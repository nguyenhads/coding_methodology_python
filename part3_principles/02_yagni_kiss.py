# Part 3 — Nguyên lý chung để viết code tốt
# Demo: YAGNI & KISS (Slide 25 & 26)

# ═══════════════════════════════════════════════════════════════════════════════
# YAGNI — You Aren't Gonna Need It
# "Không thêm tính năng khi chưa cần"
# ═══════════════════════════════════════════════════════════════════════════════

# ─── Vi phạm YAGNI: AI gen ra khi chỉ yêu cầu "cộng và trừ" ─────────────────


class SuperCalculatorBad:
    """AI gen: nhiều tính năng không được yêu cầu."""

    def __init__(self):
        self.history = []  # Không ai yêu cầu!
        self.memory = 0  # Không ai yêu cầu!
        self.scientific_mode = False
        self.currency_rates = {
            "USD_VND": 25_000,
            "EUR_VND": 27_000,
        }  # Không ai yêu cầu!

    def add(self, a: float, b: float) -> float:
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a: float, b: float) -> float:
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def convert_currency(self, amount: float, from_: str, to_: str) -> float:
        # Không ai yêu cầu tính năng này!
        rate_from = self.currency_rates.get(f"{from_}_VND", 1)
        rate_to = self.currency_rates.get(f"{to_}_VND", 1)
        return amount * rate_from / rate_to

    def show_history(self):
        return self.history


# ─── Tuân thủ YAGNI: chỉ build những gì cần ─────────────────────────────────


class Calculator:
    """Chỉ có những gì được yêu cầu. Thêm sau khi có yêu cầu thực tế."""

    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b


# ═══════════════════════════════════════════════════════════════════════════════
# KISS — Keep It Simple, Stupid
# "Luôn ưu tiên giải pháp đơn giản nhất có thể hoạt động đúng"
# ═══════════════════════════════════════════════════════════════════════════════

# ─── Vi phạm KISS: quá phức tạp ──────────────────────────────────────────────


def is_even_bad(number: int) -> bool:
    binary = bin(number)[2:]
    last_digit = binary[-1]
    return int(last_digit) == 0


# ─── KISS: đơn giản, rõ ràng, đủ đúng ───────────────────────────────────────


def is_even(number: int) -> bool:
    return number % 2 == 0


# ─── KISS trong thiết kế: tránh abstraction sớm ──────────────────────────────


# Over-engineered: Strategy Pattern khi 3 dòng là đủ
class DiscountStrategy:
    def apply(self, price: float) -> float:
        raise NotImplementedError


class MemberDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price * 0.9


class GoldDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price * 0.8


class PriceCalculator:
    def __init__(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def calculate(self, price: float) -> float:
        return self.strategy.apply(price)


# KISS: if/else là đủ khi chỉ có 2-3 trường hợp
def apply_discount(price: float, tier: str) -> float:
    if tier == "gold":
        return price * 0.8
    if tier == "member":
        return price * 0.9
    return price


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== YAGNI ===")
    calc = Calculator()
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")

    print("\n=== KISS: is_even ===")
    for n in range(1, 7):
        print(f"  {n} is even: {is_even(n)}")

    print("\n=== KISS: apply_discount ===")
    price = 100_000
    for tier in ["guest", "member", "gold"]:
        final = apply_discount(price, tier)
        print(f"  {tier}: {final:,.0f} VND")
