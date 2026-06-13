# Bài tập 3 — DRY & KISS (Slide 52 — Đáp án)

# ─── DRY: một hàm, nhiều ngôn ngữ ─────────────────────────────────────────────

GREETINGS = {
    "vi": "Xin chào",
    "en": "Hello",
    "jp": "こんにちは",
}


def greet(name: str, lang: str = "vi") -> None:
    """In lời chào theo ngôn ngữ chỉ định.

    Args:
        name: Tên người cần chào
        lang: Mã ngôn ngữ — "vi", "en", hoặc "jp"

    Raises:
        ValueError: Nếu lang không được hỗ trợ
    """
    greeting = GREETINGS.get(lang)
    if greeting is None:
        raise ValueError(f"Ngôn ngữ không hỗ trợ: {lang!r}. Chọn: {list(GREETINGS)}")
    print(f"{greeting}, {name}!")


# ─── KISS: đơn giản và đúng ───────────────────────────────────────────────────


def is_even(number: int) -> bool:
    return number % 2 == 0


# ─── Dễ mở rộng ──────────────────────────────────────────────────────────────
# Thêm ngôn ngữ mới: chỉ thêm vào dict, không sửa logic

GREETINGS["fr"] = "Bonjour"
GREETINGS["es"] = "Hola"


if __name__ == "__main__":
    print("=== DRY Greet ===")
    greet("Alice", "vi")
    greet("Bob", "en")
    greet("Charlie", "jp")
    greet("Diana", "fr")

    try:
        greet("Eve", "kr")
    except ValueError as e:
        print(f"Lỗi (expected): {e}")

    print("\n=== KISS is_even ===")
    for n in range(1, 8):
        print(f"  {n}: {'chẵn' if is_even(n) else 'lẻ'}")

    print("\nLesson: Methodology tốt = code dễ mở rộng, dễ test, dễ đọc.")
