# Part 1 — Clean Code & PEP-8
# Demo: Type Hints & Docstrings (Slide 7)

# ─── Hàm KHÔNG có type hints / docstring ─────────────────────────────────────


def calculate_bmi_bad(height, weight):
    bmi = weight / (height / 100) ** 2
    if bmi < 18.5:
        return "Thiếu cân"
    elif bmi <= 25:
        return "Bình thường"
    return "Thừa cân"


# ─── Hàm CÓ type hints + docstring đầy đủ ────────────────────────────────────


def calculate_bmi(height_cm: float, weight_kg: float) -> dict:
    """Tính chỉ số BMI và phân loại kết quả.

    Args:
        height_cm: Chiều cao tính bằng cm (ví dụ: 170.0)
        weight_kg: Cân nặng tính bằng kg (ví dụ: 70.0)

    Returns:
        Dict gồm 'bmi' (float, làm tròn 2 chữ số) và 'category' (str)

    Raises:
        ValueError: Nếu height_cm hoặc weight_kg không dương
    """
    if height_cm <= 0 or weight_kg <= 0:
        raise ValueError("Chiều cao và cân nặng phải dương.")

    bmi = weight_kg / (height_cm / 100) ** 2

    if bmi < 18.5:
        category = "Thiếu cân"
    elif bmi <= 25:
        category = "Bình thường"
    else:
        category = "Thừa cân"

    return {"bmi": round(bmi, 2), "category": category}


# ─── Type hints trong function phức tạp hơn ──────────────────────────────────

from typing import Optional


def find_user(user_id: int, active_only: bool = True) -> Optional[dict]:
    """Tìm user theo ID.

    Args:
        user_id: ID của user cần tìm
        active_only: Nếu True, chỉ tìm trong user đang active

    Returns:
        Dict thông tin user, hoặc None nếu không tìm thấy
    """
    users_db = {
        1: {"name": "Alice", "active": True},
        2: {"name": "Bob", "active": False},
    }
    user = users_db.get(user_id)
    if user is None:
        return None
    if active_only and not user["active"]:
        return None
    return user


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    result = calculate_bmi(height_cm=170, weight_kg=70)
    print(f"BMI: {result['bmi']} — {result['category']}")

    result2 = calculate_bmi(height_cm=160, weight_kg=45)
    print(f"BMI: {result2['bmi']} — {result2['category']}")

    try:
        calculate_bmi(height_cm=0, weight_kg=70)
    except ValueError as e:
        print(f"Lỗi (expected): {e}")

    user = find_user(1)
    print(f"User 1: {user}")

    user_inactive = find_user(2)
    print(f"User 2 (active_only=True): {user_inactive}")
