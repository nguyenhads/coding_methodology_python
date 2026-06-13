# Part 4 — Coding trong kỷ nguyên AI
# Demo: Security Risks từ AI-Generated Code (Slide 39)
# CẢNH BÁO: Các ví dụ "bad" bên dưới là ANTI-PATTERNS — đừng dùng trong production

import os
import sqlite3
import tempfile
from pathlib import Path

# ═══════════════════════════════════════════════════════════════════════════════
# Risk 1: SQL Injection
# ═══════════════════════════════════════════════════════════════════════════════


def setup_test_db(db_path: str) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT, role TEXT)"
        )
        conn.execute("INSERT INTO users VALUES ('Alice', 'alice@example.com', 'user')")
        conn.execute("INSERT INTO users VALUES ('Admin', 'admin@example.com', 'admin')")
        conn.commit()


# BAD: SQL Injection vulnerable
def get_user_bad(db_path: str, username: str) -> list:
    with sqlite3.connect(db_path) as conn:
        query = f"SELECT * FROM users WHERE name = '{username}'"
        print(f"  Query: {query}")
        return conn.execute(query).fetchall()


# GOOD: Parameterized query
def get_user(db_path: str, username: str) -> list:
    with sqlite3.connect(db_path) as conn:
        return conn.execute(
            "SELECT * FROM users WHERE name = ?",
            (username,),
        ).fetchall()


# ═══════════════════════════════════════════════════════════════════════════════
# Risk 2: Hardcoded Secrets
# ═══════════════════════════════════════════════════════════════════════════════

# BAD: Secret trong code — sẽ bị commit lên GitHub!
# API_KEY = "sk-1234abcd-this-is-a-real-secret"  # KHÔNG BAO GIỜ LÀM VẬY


# GOOD: Đọc từ environment variable
def get_api_key() -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise EnvironmentError("ANTHROPIC_API_KEY chưa được cấu hình")
    return api_key


# ═══════════════════════════════════════════════════════════════════════════════
# Risk 3: Broad Exception Catch
# ═══════════════════════════════════════════════════════════════════════════════


# BAD: Bắt tất cả, kể cả KeyboardInterrupt, SystemExit
def process_data_bad(data: list) -> list:
    try:
        return [int(x) for x in data]
    except:  # Bắt tất cả — không bao giờ làm vậy
        pass
    return []


# GOOD: Chỉ bắt lỗi cụ thể, xử lý có ý nghĩa
def process_data(data: list) -> list[int]:
    result = []
    for item in data:
        try:
            result.append(int(item))
        except (ValueError, TypeError) as e:
            print(f"  [Warning] Bỏ qua giá trị không hợp lệ {item!r}: {e}")
    return result


# ═══════════════════════════════════════════════════════════════════════════════
# Risk 4: Inconsistent Naming (Slide 42 — Red Flag #5)
# ═══════════════════════════════════════════════════════════════════════════════


# BAD: AI không đọc CLAUDE.md → trộn 3 conventions
class UserServiceBad:
    def get_user(self, user_id: int): ...  # snake_case
    def fetchOrder(self, order_id: int): ...  # camelCase
    def retrieve_product(self, pid: int): ...  # snake_case


# GOOD: Nhất quán
class UserService:
    def get_user(self, user_id: int) -> dict | None: ...
    def get_order(self, order_id: int) -> dict | None: ...
    def get_product(self, product_id: int) -> dict | None: ...


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = f.name

    try:
        setup_test_db(db_path)

        print("=== Risk 1: SQL Injection ===")
        print("Normal query:")
        print(f"  Result: {get_user(db_path, 'Alice')}")

        print("\nSQL Injection attack — bad query:")
        malicious_input = "' OR '1'='1"
        result_bad = get_user_bad(db_path, malicious_input)
        print(f"  BAD: trả về {len(result_bad)} rows (tất cả users!): {result_bad}")

        print("\nSQL Injection attack — good (parameterized):")
        result_good = get_user(db_path, malicious_input)
        print(
            f"  GOOD: trả về {len(result_good)} rows (đúng, không có ai tên này): {result_good}"
        )

    finally:
        Path(db_path).unlink(missing_ok=True)

    print("\n=== Risk 2: Secrets ===")
    try:
        key = get_api_key()
    except EnvironmentError as e:
        print(f"  {e}")
        print("  Fix: export ANTHROPIC_API_KEY='your-key' trong terminal")

    print("\n=== Risk 3: Exception Handling ===")
    data = ["1", "2", "abc", None, "4", "3.5"]
    print(f"  Input: {data}")
    print(f"  process_data_bad: {process_data_bad(data)}")
    print(f"  process_data:     {process_data(data)}")
