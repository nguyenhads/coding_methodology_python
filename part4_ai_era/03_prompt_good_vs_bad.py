# Part 4 — Coding trong kỷ nguyên AI
# Demo: Viết Prompt như Specification (Slide 35)
#
# File này không chạy với AI — nó DEMO sự khác biệt
# giữa prompt kém và prompt tốt, và kết quả AI sinh ra

# ═══════════════════════════════════════════════════════════════════════════════
# Prompt kém → AI gen code mơ hồ
# ═══════════════════════════════════════════════════════════════════════════════

PROMPT_BAD = """
Viết hàm tính BMI
"""


# AI có thể gen ra:
def calculate_bmi_from_bad_prompt(height, weight):
    return weight / height**2  # Đơn vị không rõ! Mét hay cm?


# ═══════════════════════════════════════════════════════════════════════════════
# Prompt tốt → AI gen code đúng
# ═══════════════════════════════════════════════════════════════════════════════

PROMPT_GOOD = """
Viết hàm `calculate_bmi` trong Python với:
- Input: height_cm (float, đơn vị cm, ví dụ 170.0), weight_kg (float, đơn vị kg, ví dụ 70.0)
- Output: dict với 2 keys: "bmi" (float, làm tròn 2 chữ số) và "category" (str)
- category: "Thiếu cân" nếu BMI < 18.5, "Bình thường" nếu 18.5-25, "Thừa cân" nếu > 25
- Raise ValueError nếu height_cm <= 0 hoặc weight_kg <= 0
- Dùng type hints đầy đủ, Google-style docstring
- Không thêm tính năng khác ngoài những gì được liệt kê
"""


# AI sẽ gen ra:
def calculate_bmi(height_cm: float, weight_kg: float) -> dict:
    """Tính chỉ số BMI và phân loại kết quả.

    Args:
        height_cm: Chiều cao tính bằng cm (ví dụ: 170.0)
        weight_kg: Cân nặng tính bằng kg (ví dụ: 70.0)

    Returns:
        Dict với 'bmi' (float, làm tròn 2 chữ số) và 'category' (str)

    Raises:
        ValueError: Nếu height_cm hoặc weight_kg không dương
    """
    if height_cm <= 0 or weight_kg <= 0:
        raise ValueError("Chiều cao và cân nặng phải dương")
    bmi = weight_kg / (height_cm / 100) ** 2
    if bmi < 18.5:
        category = "Thiếu cân"
    elif bmi <= 25:
        category = "Bình thường"
    else:
        category = "Thừa cân"
    return {"bmi": round(bmi, 2), "category": category}


# ═══════════════════════════════════════════════════════════════════════════════
# 5 Elements của Prompt tốt
# ═══════════════════════════════════════════════════════════════════════════════

PROMPT_TEMPLATE = """
[CONTEXT] Tôi đang làm dự án health tracking app, dùng Python 3.12.
File services/health.py dùng snake_case, Google-style docstring.

[FUNCTION] Viết hàm `{function_name}` với:

[TYPES]
- Input:  {inputs}
- Output: {output}

[CONSTRAINTS]
{constraints}

[EXAMPLES]
{examples}

[SCOPE] Chỉ implement đúng function này. Không thêm class, không thêm imports không cần thiết.
"""

# Ví dụ điền vào template:
PROMPT_EXAMPLE = PROMPT_TEMPLATE.format(
    function_name="calculate_bmi",
    inputs="height_cm: float (cm), weight_kg: float (kg)",
    output='dict với "bmi" (float, 2 chữ số) và "category" (str)',
    constraints="""- category: "Thiếu cân" < 18.5, "Bình thường" 18.5-25, "Thừa cân" > 25
- Raise ValueError nếu height_cm <= 0 hoặc weight_kg <= 0""",
    examples="""- calculate_bmi(170, 70) → {"bmi": 24.22, "category": "Bình thường"}
- calculate_bmi(0, 70)  → ValueError""",
)


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Prompt kém → kết quả mơ hồ ===")
    print("PROMPT:", PROMPT_BAD.strip())
    result_bad = calculate_bmi_from_bad_prompt(1.70, 70)
    print(f"Output (không rõ đơn vị): {result_bad:.2f}")

    print("\n=== Prompt tốt → kết quả chính xác ===")
    result_good = calculate_bmi(170, 70)
    print(f"Output: {result_good}")

    print("\n=== Template prompt chuẩn ===")
    print(PROMPT_EXAMPLE)
