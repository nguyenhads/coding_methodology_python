# Part 2 — Viết Code Pythonic
# Demo: Comparisons, Conditions & Underscore Conventions (Slide 17 & 18)

# ─── So sánh Pythonic ─────────────────────────────────────────────────────────

result = None
items = []
is_valid = True
score = 85
active_users = {"alice", "bob", "charlie"}
user = "alice"

# 1. So sánh None: dùng 'is', không dùng '=='
if result is None:
    pass  # Đúng
# if result == None: pass  # Sai

# 2. Boolean không cần '== True'
if is_valid:
    pass  # Đúng
# if is_valid == True: pass  # Sai

# 3. Container rỗng = False
if not items:
    print("Danh sách rỗng")
# if len(items) == 0: pass  # Sai (thừa)

# 4. Membership test dùng 'in' — O(1) với set
if user in active_users:
    print(f"{user} đang online")

# 5. Chaining comparison — như toán học
if 0 <= score <= 100:
    print(f"Điểm hợp lệ: {score}")

# ─── Underscore Conventions ───────────────────────────────────────────────────


class BankAccount:
    def __init__(self, owner: str, initial_balance: float):
        self.owner = owner
        self._balance = initial_balance  # _var: "nội bộ, không nên truy cập từ ngoài"
        self.__pin = "1234"  # __var: Python bảo vệ (name mangling)

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Số tiền nạp phải dương")
        self._balance += amount
        print(f"Nạp {amount:,.0f} VND. Số dư: {self._balance:,.0f} VND")

    def withdraw(self, amount: float, pin: str) -> None:
        if pin != self.__pin:
            raise PermissionError("PIN sai")
        if amount > self._balance:
            raise ValueError("Số dư không đủ")
        self._balance -= amount
        print(f"Rút {amount:,.0f} VND. Số dư: {self._balance:,.0f} VND")

    def get_balance(self) -> float:
        return self._balance

    def __str__(self) -> str:  # __method__: dunder method
        return f"BankAccount({self.owner}, {self._balance:,.0f} VND)"

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance})"


# _ dùng cho biến tạm không cần đến
def get_name_and_age() -> tuple[str, int]:
    return "Alice", 30


name, _ = get_name_and_age()  # Bỏ qua age

# _ trong vòng lặp
for _ in range(3):
    print("Lặp 3 lần, không cần index")

# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    account = BankAccount("Alice", 1_000_000)
    print(account)

    account.deposit(500_000)
    account.withdraw(200_000, pin="1234")

    try:
        account.withdraw(100_000, pin="wrong")
    except PermissionError as e:
        print(f"Lỗi (expected): {e}")

    print(f"Số dư cuối: {account.get_balance():,.0f} VND")
    print(repr(account))
