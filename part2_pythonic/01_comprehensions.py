# Part 2 — Viết Code Pythonic
# Demo: Comprehensions (Slide 15)

emails = [
    "alice@gmail.com",
    "bob@company.com",
    "charlie@gmail.com",
    "diana@company.com",
]

numbers = [1, 2, 3, 4, 5, 6]

students = [
    {"name": "Alice", "gpa": 3.8},
    {"name": "Bob", "gpa": 3.2},
    {"name": "Charlie", "gpa": 3.6},
    {"name": "Diana", "gpa": 2.9},
]

# ─── List Comprehension ───────────────────────────────────────────────────────

# Không Pythonic
squares_of_even_bad = []
for n in numbers:
    if n % 2 == 0:
        squares_of_even_bad.append(n**2)

# Pythonic
squares_of_even = [n**2 for n in numbers if n % 2 == 0]
# → [4, 16, 36]

# Lấy tên sinh viên GPA cao theo Pythonic
honor_students = [s["name"].upper() for s in students if s["gpa"] >= 3.5]
# → ['ALICE', 'CHARLIE']

# ─── Dict Comprehension ───────────────────────────────────────────────────────

names = ["Alice", "Bob", "Charlie"]

# Không Pythonic
name_lengths_bad = {}
for name in names:
    name_lengths_bad[name] = len(name)

# Pythonic
name_lengths = {name: len(name) for name in names}
# → {"Alice": 5, "Bob": 3, "Charlie": 7}

# GPA lookup dict
gpa_lookup = {s["name"]: s["gpa"] for s in students}

# ─── Set Comprehension ────────────────────────────────────────────────────────

# Lấy danh sách domain email duy nhất
unique_domains = {email.split("@")[1] for email in emails}
# → {'gmail.com', 'company.com'}

# ─── Khi nào KHÔNG dùng Comprehension ────────────────────────────────────────


# Logic phức tạp → vòng lặp thường dễ đọc hơn
def process_students(students: list[dict]) -> list[str]:
    result = []
    for s in students:
        if s["gpa"] >= 3.5:
            label = "Xuất sắc" if s["gpa"] >= 3.7 else "Giỏi"
            result.append(f"{s['name']}: {label}")
    return result


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("squares_of_even:", squares_of_even)
    print("honor_students:", honor_students)
    print("name_lengths:", name_lengths)
    print("unique_domains:", unique_domains)
    print("gpa_lookup:", gpa_lookup)
    print("process_students:", process_students(students))
