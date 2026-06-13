# Part 3 — Nguyên lý chung để viết code tốt
# Demo: Defensive Programming & System Boundary (Slide 27 & 28)

import re

# ═══════════════════════════════════════════════════════════════════════════════
# Defensive Programming
# ═══════════════════════════════════════════════════════════════════════════════

# ─── Không defensive ──────────────────────────────────────────────────────────


def divide_bad(a, b):
    return a / b  # ZeroDivisionError nếu b=0


# ─── Defensive ────────────────────────────────────────────────────────────────


def divide(a: float, b: float) -> float:
    """Chia hai số.

    Raises:
        TypeError: Nếu a hoặc b không phải số
        ValueError: Nếu b bằng 0
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError(f"Cần kiểu số, nhận được: {type(a)}, {type(b)}")
    if b == 0:
        raise ValueError("Không thể chia cho 0")
    return a / b


# ═══════════════════════════════════════════════════════════════════════════════
# System Boundary — Validate ở đâu?
# ═══════════════════════════════════════════════════════════════════════════════
#
# System boundary = điểm dữ liệu đến từ bên ngoài (user, API, file, database)
# Internal code (A gọi B, cả 2 bạn viết) → không cần validate lại

# ─── Boundary: User Input ────────────────────────────────────────────────────


def handle_registration(raw_email: str, raw_age: str) -> dict:
    """Xử lý form đăng ký — validate tại system boundary.

    Args:
        raw_email: Email từ form (chưa tin tưởng)
        raw_age: Tuổi từ form (chưa tin tưởng, có thể là string)

    Returns:
        User dict đã được validate
    """
    if not raw_email or "@" not in raw_email:
        raise ValueError(f"Email không hợp lệ: {raw_email!r}")

    if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", raw_email):
        raise ValueError(f"Email không đúng định dạng: {raw_email!r}")

    try:
        age = int(raw_age)
    except (ValueError, TypeError):
        raise ValueError(f"Tuổi phải là số nguyên, nhận được: {raw_age!r}")

    if not (0 < age < 150):
        raise ValueError(f"Tuổi không hợp lệ: {age}")

    user = {"email": raw_email.lower().strip(), "age": age}
    _create_user_account(user)  # Internal function — không validate lại
    return user


def _create_user_account(user: dict) -> None:
    """Internal function — nhận user đã được validate từ handle_registration."""
    _send_welcome_email(user["email"])
    _log_new_user(user)


def _send_welcome_email(email: str) -> None:
    print(f"[Email] Gửi chào mừng tới {email}")


def _log_new_user(user: dict) -> None:
    print(f"[Log] User mới: {user}")


# ─── Boundary: API Response ───────────────────────────────────────────────────


def handle_payment_webhook(payload: dict) -> None:
    """Xử lý webhook từ payment gateway — validate tại boundary."""
    required_fields = {"transaction_id", "status", "amount"}
    missing = required_fields - payload.keys()
    if missing:
        raise ValueError(f"Webhook thiếu fields: {missing}")

    if payload["status"] not in {"success", "failed", "pending"}:
        raise ValueError(f"Status không hợp lệ: {payload['status']!r}")

    if not isinstance(payload["amount"], (int, float)) or payload["amount"] < 0:
        raise ValueError(f"Amount không hợp lệ: {payload['amount']}")

    _update_order_status(payload["transaction_id"], payload["status"])


def _update_order_status(transaction_id: str, status: str) -> None:
    print(f"[DB] Update order {transaction_id} → {status}")


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Defensive Programming ===")
    print(f"10 / 2 = {divide(10, 2)}")
    try:
        divide(10, 0)
    except ValueError as e:
        print(f"Lỗi (expected): {e}")
    try:
        divide("a", 2)
    except TypeError as e:
        print(f"Lỗi (expected): {e}")

    print("\n=== System Boundary: User Input ===")
    try:
        user = handle_registration("alice@example.com", "28")
        print(f"Đăng ký thành công: {user}")
    except ValueError as e:
        print(f"Lỗi: {e}")

    print()
    for bad_input in [
        ("not-an-email", "25"),
        ("alice@example.com", "abc"),
        ("alice@example.com", "999"),
    ]:
        try:
            handle_registration(*bad_input)
        except ValueError as e:
            print(f"Validation fail (expected): {e}")

    print("\n=== System Boundary: Webhook ===")
    handle_payment_webhook(
        {"transaction_id": "TXN001", "status": "success", "amount": 150_000}
    )
    try:
        handle_payment_webhook({"transaction_id": "TXN002", "status": "invalid"})
    except ValueError as e:
        print(f"Webhook invalid (expected): {e}")
