# Bài tập 1 — PEP-8 Refactoring (Slide 47)
# NHIỆM VỤ: Refactor đoạn code sau theo PEP-8
# Gợi ý: snake_case, 4 spaces, khoảng trắng, docstring, type hints, return có ý nghĩa


def calculateBMI(height, weight):
    BMI = weight / (height**2)
    if BMI <= 18.5:
        return "Thiếu cân"
    elif BMI <= 25:
        return "Bình thường"
    else:
        return "Thừa cân"


print("\nResults:")
calculateBMI(height=1.70, weight=70)
