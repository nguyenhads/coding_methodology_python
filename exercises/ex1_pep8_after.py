# Bài tập 1 — PEP-8 Refactoring (Slide 48 — Đáp án)


def calculate_bmi(height_m: float, weight_kg: float) -> str:
    """Tính chỉ số BMI và phân loại kết quả.

    Args:
        height_m: Chiều cao tính bằng mét (ví dụ: 1.70)
        weight_kg: Cân nặng tính bằng kg (ví dụ: 70.0)

    Returns:
        Phân loại BMI: "Thiếu cân", "Bình thường", hoặc "Thừa cân"

    Raises:
        ValueError: Nếu chiều cao hoặc cân nặng không dương
    """
    if height_m <= 0 or weight_kg <= 0:
        raise ValueError("Chiều cao và cân nặng phải dương")

    bmi = weight_kg / height_m**2

    if bmi <= 18.5:
        return "Thiếu cân"
    elif bmi <= 25:
        return "Bình thường"
    return "Thừa cân"


if __name__ == "__main__":
    print("\nKết quả:")
    print(calculate_bmi(height_m=1.70, weight_kg=70))
    print(calculate_bmi(height_m=1.60, weight_kg=45))
    print(calculate_bmi(height_m=1.75, weight_kg=90))
