# Part 3 — Nguyên lý chung để viết code tốt
# Demo: Separation of Concerns (Slide 30)

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")

# ═══════════════════════════════════════════════════════════════════════════════
# Không tốt: một hàm làm quá nhiều việc
# ═══════════════════════════════════════════════════════════════════════════════


def process_user_bad(user: dict) -> bool:
    # Validate
    if not user.get("email") or "@" not in user["email"]:
        return False

    # Lưu DB
    print(f"[DB] INSERT INTO users VALUES ('{user['email']}')")

    # Gửi email
    print(f"[SMTP] Gửi Welcome email đến {user['email']}")

    # Log
    print(f"[Log] New user registered: {user['email']}")

    # Tạo profile
    print(f"[DB] INSERT INTO profiles VALUES ('{user['email']}', 'default')")

    # Gửi notification cho admin
    print(f"[Slack] New user alert: {user['email']}")

    return True


# ═══════════════════════════════════════════════════════════════════════════════
# Tốt: tách trách nhiệm rõ ràng
# ═══════════════════════════════════════════════════════════════════════════════


@dataclass
class User:
    email: str
    name: str
    age: int


# Mỗi function chỉ làm 1 việc


def validate_user(user: User) -> None:
    if not user.email or "@" not in user.email:
        raise ValueError(f"Email không hợp lệ: {user.email!r}")
    if not user.name:
        raise ValueError("Tên không được để trống")
    if not (0 < user.age < 150):
        raise ValueError(f"Tuổi không hợp lệ: {user.age}")


def save_user(user: User) -> str:
    user_id = f"USR-{abs(hash(user.email)) % 10000:04d}"
    print(f"[DB] INSERT user: {user.email} → id={user_id}")
    return user_id


def create_default_profile(user_id: str) -> None:
    print(f"[DB] INSERT profile for user_id={user_id}")


def notify_user(user: User) -> None:
    print(f"[SMTP] Welcome email → {user.email}")


def notify_admin(user: User) -> None:
    print(f"[Slack] New user alert: {user.email}")


def log_registration(user: User, user_id: str) -> None:
    logger.info("New user registered: %s (id=%s)", user.email, user_id)


# Orchestrator: chỉ điều phối, không chứa logic
def process_user(user: User) -> str:
    """Xử lý đăng ký user mới.

    Returns:
        user_id được tạo

    Raises:
        ValueError: Nếu dữ liệu user không hợp lệ
    """
    validate_user(user)
    user_id = save_user(user)
    create_default_profile(user_id)
    notify_user(user)
    notify_admin(user)
    log_registration(user, user_id)
    return user_id


# ─── Lợi ích trong AI era ─────────────────────────────────────────────────────
# Khi muốn đổi email provider: chỉ sửa notify_user()
# Khi muốn đổi DB: chỉ sửa save_user()
# Khi muốn thêm logic validate: chỉ sửa validate_user()
# AI có thể sửa từng phần mà không ảnh hưởng phần khác

# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== BAD: Một hàm làm mọi thứ ===")
    process_user_bad({"email": "alice@example.com", "name": "Alice"})

    print("\n=== GOOD: Separation of Concerns ===")
    alice = User(email="alice@example.com", name="Alice", age=28)
    user_id = process_user(alice)
    print(f"Kết quả: user_id = {user_id}")

    print("\n=== Test validate riêng lẻ ===")
    try:
        validate_user(User(email="not-an-email", name="Bob", age=25))
    except ValueError as e:
        print(f"Validation error (expected): {e}")
