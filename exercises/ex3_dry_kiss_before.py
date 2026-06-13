# Bài tập 3 — DRY & KISS (Slide 51)
# NHIỆM VỤ: Refactor áp dụng DRY và KISS

# Vi phạm DRY: lặp logic greeting
def greeting_vn(name):
    print(f"Xin chào, {name}!")


def greeting_en(name):
    print(f"Hello, {name}!")


def greeting_jp(name):
    print(f"こんにちは、{name}!")


# Vi phạm KISS: quá phức tạp cho bài toán đơn giản
def is_even_complex(number):
    binary = bin(number)[2:]
    last_digit = binary[-1]
    return int(last_digit) == 0


greeting_vn("Alice")
greeting_en("Bob")
greeting_jp("Charlie")
print(is_even_complex(4))
print(is_even_complex(7))
