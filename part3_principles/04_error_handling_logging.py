# Part 3 — Nguyên lý chung để viết code tốt
# Demo: Error Handling đúng cách & Logging (Slide 29 & 31)

import json
import logging
import os
from pathlib import Path

# ─── Cấu hình logging (làm 1 lần ở entry point) ─────────────────────────────

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%H:%M:%S",
    handlers=[logging.StreamHandler()],
)

logger = logging.getLogger(__name__)

# ═══════════════════════════════════════════════════════════════════════════════
# Error Handling
# ═══════════════════════════════════════════════════════════════════════════════

# ─── Sai: bắt lỗi quá chung, nuốt lỗi ───────────────────────────────────────


def load_config_bad(file_path: str) -> dict:
    try:
        with open(file_path) as f:
            return json.load(f)
    except Exception:
        pass  # Nguy hiểm! Không biết lỗi gì xảy ra, trả về None âm thầm


# ─── Đúng: bắt lỗi cụ thể, xử lý có ý nghĩa ─────────────────────────────────


class ConfigError(Exception):
    pass


def load_config(file_path: str) -> dict:
    """Đọc file cấu hình JSON.

    Raises:
        ConfigError: Nếu file không tìm thấy hoặc không đúng định dạng
        ValueError: Nếu giá trị trong config không hợp lệ
    """
    try:
        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)
            _ = 10 / data.get("divisor", 1)
            return data

    except FileNotFoundError:
        logger.error("File không tồn tại: %s", file_path)
        raise ConfigError(f"Config file '{file_path}' không tìm thấy")

    except json.JSONDecodeError as e:
        logger.error("File không đúng định dạng JSON: %s — %s", file_path, e)
        raise ConfigError(f"Config file '{file_path}' không phải JSON hợp lệ") from e

    except ZeroDivisionError:
        logger.error("Giá trị 'divisor' bằng 0 trong %s", file_path)
        raise ValueError("Config không hợp lệ: 'divisor' phải khác 0")


# ═══════════════════════════════════════════════════════════════════════════════
# Logging — đúng level
# ═══════════════════════════════════════════════════════════════════════════════


def process_order(order_id: str, amount: float, attempt: int = 1) -> bool:
    logger.debug("Bắt đầu xử lý đơn hàng #%s, attempt %d", order_id, attempt)

    if amount <= 0:
        logger.error("Số tiền không hợp lệ: %s cho đơn hàng #%s", amount, order_id)
        return False

    if attempt > 1:
        logger.warning("Retry lần %d cho đơn hàng #%s", attempt, order_id)

    logger.info("Xử lý đơn hàng #%s thành công: %s VND", order_id, f"{amount:,.0f}")
    return True


def connect_database(url: str) -> bool:
    if not url:
        logger.critical("DATABASE_URL không được cấu hình!")
        return False
    logger.info("Kết nối database: %s", url[:20] + "...")
    return True


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Error Handling: load_config ===\n")

    # Test file không tồn tại
    try:
        load_config("non_existent.json")
    except ConfigError as e:
        print(f"ConfigError: {e}\n")

    # Test file JSON không hợp lệ
    import tempfile

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        f.write("{invalid json}")
        bad_json_path = f.name

    try:
        load_config(bad_json_path)
    except ConfigError as e:
        print(f"ConfigError: {e}\n")
    finally:
        os.unlink(bad_json_path)

    # Test config hợp lệ
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump({"divisor": 2, "env": "dev"}, f)
        good_json_path = f.name

    try:
        config = load_config(good_json_path)
        print(f"Config loaded: {config}\n")
    finally:
        os.unlink(good_json_path)

    print("=== Logging Levels ===\n")
    process_order("ORD-001", 150_000)
    process_order("ORD-002", 0)
    process_order("ORD-003", 200_000, attempt=2)
    connect_database("postgresql://localhost/mydb")
    connect_database("")
