# Part 2 — Viết Code Pythonic
# Demo: Slicing, Unpacking, Enumerate, Zip (Slide 19 & 20)

# ─── Slicing ──────────────────────────────────────────────────────────────────

data = [10, 20, 30, 40, 50, 60]

first_three = data[:3]  # [10, 20, 30]
last_two = data[-2:]  # [50, 60]
every_other = data[::2]  # [10, 30, 50]
reversed_ = data[::-1]  # [60, 50, 40, 30, 20, 10]
middle = data[1:-1]  # [20, 30, 40, 50]

# Slicing trên string
text = "hello world"
first_word = text[:5]  # "hello"
last_word = text[-5:]  # "world"
no_spaces = text.replace(" ", "")

# ─── Unpacking ────────────────────────────────────────────────────────────────

first, *middle_vals, last = data  # first=10, middle=[20,30,40,50], last=60

a, b = 1, 2
a, b = b, a  # Swap không cần temp variable

# Tuple unpacking
point = (3, 4)
x, y = point

# Nested unpacking
coords = [(1, 2), (3, 4), (5, 6)]
for x, y in coords:
    print(f"  ({x}, {y})")

# ─── Enumerate ────────────────────────────────────────────────────────────────

fruits = ["apple", "banana", "cherry"]

# Không Pythonic
for i in range(len(fruits)):
    print(f"  {i + 1}. {fruits[i]}")

# Pythonic
for idx, fruit in enumerate(fruits, start=1):
    print(f"  {idx}. {fruit}")

# ─── Zip ──────────────────────────────────────────────────────────────────────

names = ["Alice", "Bob", "Charlie"]
scores = [95, 87, 78]
grades = ["A", "B+", "B"]

# Không Pythonic
for i in range(len(names)):
    print(f"  {names[i]}: {scores[i]} ({grades[i]})")

# Pythonic
for name, score, grade in zip(names, scores, grades):
    print(f"  {name}: {score} ({grade})")

# Tạo dict từ 2 list
student_scores = dict(zip(names, scores))
# → {"Alice": 95, "Bob": 87, "Charlie": 78}

# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Slicing ===")
    print(f"data:        {data}")
    print(f"first_three: {first_three}")
    print(f"last_two:    {last_two}")
    print(f"every_other: {every_other}")
    print(f"reversed:    {reversed_}")

    print("\n=== Unpacking ===")
    print(f"first={first}, middle={middle_vals}, last={last}")
    print(f"Swap a, b: {a}, {b}")

    print("\n=== Enumerate (start=1) ===")
    for idx, fruit in enumerate(fruits, start=1):
        print(f"  {idx}. {fruit}")

    print("\n=== Zip ===")
    for name, score, grade in zip(names, scores, grades):
        print(f"  {name}: {score} ({grade})")

    print("\n=== Dict từ zip ===")
    print(student_scores)
