# Part 4 — Coding trong kỷ nguyên AI
# Demo: TDD as AI Specification (Slide 37 & 38)
#
# Workflow:
#   Bước 1: Viết tests trước (file này)
#   Bước 2: Prompt AI — "Viết implementation để pass tất cả tests sau"
#   Bước 3: AI gen code (xem services.py cùng thư mục)
#   Bước 4: Run: pytest part4_ai_era/ -v

# ─── Implementation (AI sẽ gen ra từ tests bên dưới) ─────────────────────────


def calculate_bmi(height_cm: float, weight_kg: float) -> dict:
    """Tính chỉ số BMI và phân loại kết quả.

    Args:
        height_cm: Chiều cao tính bằng cm
        weight_kg: Cân nặng tính bằng kg

    Returns:
        Dict với 'bmi' (float, làm tròn 2 chữ số) và 'category' (str)

    Raises:
        ValueError: Nếu height_cm hoặc weight_kg không dương
    """
    if height_cm <= 0:
        raise ValueError("Chiều cao phải dương")
    if weight_kg <= 0:
        raise ValueError("Cân nặng phải dương")

    bmi = weight_kg / (height_cm / 100) ** 2

    if bmi < 18.5:
        category = "Thiếu cân"
    elif bmi <= 25:
        category = "Bình thường"
    else:
        category = "Thừa cân"

    return {"bmi": round(bmi, 2), "category": category}


# ─── Tests (viết TRƯỚC khi có implementation) ─────────────────────────────────
# Đây là "specification" cho AI — tests định nghĩa hành vi mong muốn

import pytest


def test_bmi_normal():
    result = calculate_bmi(height_cm=170, weight_kg=70)
    assert result["category"] == "Bình thường"
    assert 24 <= result["bmi"] <= 25


def test_bmi_underweight():
    result = calculate_bmi(height_cm=170, weight_kg=45)
    assert result["category"] == "Thiếu cân"
    assert result["bmi"] < 18.5


def test_bmi_overweight():
    result = calculate_bmi(height_cm=160, weight_kg=80)
    assert result["category"] == "Thừa cân"
    assert result["bmi"] > 25


def test_bmi_rounds_to_2_decimals():
    result = calculate_bmi(height_cm=175, weight_kg=73)
    assert isinstance(result["bmi"], float)
    decimal_places = len(str(result["bmi"]).split(".")[-1])
    assert decimal_places <= 2


def test_bmi_invalid_height_zero():
    with pytest.raises(ValueError, match="Chiều cao phải dương"):
        calculate_bmi(height_cm=0, weight_kg=70)


def test_bmi_invalid_height_negative():
    with pytest.raises(ValueError):
        calculate_bmi(height_cm=-10, weight_kg=70)


def test_bmi_invalid_weight_zero():
    with pytest.raises(ValueError, match="Cân nặng phải dương"):
        calculate_bmi(height_cm=170, weight_kg=0)


def test_bmi_boundary_normal_lower():
    # BMI = 18.5 → vẫn là Bình thường
    result = calculate_bmi(height_cm=185, weight_kg=63.3)
    assert result["category"] == "Bình thường"


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== TDD Demo: Tests pass với implementation ===")
    print(f"BMI(170, 70) = {calculate_bmi(170, 70)}")
    print(f"BMI(170, 45) = {calculate_bmi(170, 45)}")
    print(f"BMI(160, 80) = {calculate_bmi(160, 80)}")

    print("\nChạy: pytest part4_ai_era/01_tdd_specification.py -v")
    print("để xem kết quả đầy đủ của tất cả tests")
