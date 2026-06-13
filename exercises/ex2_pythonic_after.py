# Bài tập 2 — Pythonic Refactoring (Slide 50 — Đáp án)

students = [
    {"name": "Alice", "gpa": 3.8},
    {"name": "Bob", "gpa": 3.2},
    {"name": "Charlie", "gpa": 3.6},
]
names = ["Anna", "Bob", "Charlie"]
ages = [25, 30, 35]
scores = [88, 72, 95, 61, 83]

# Bài 1: List comprehension
result = [s["name"].upper() for s in students if s["gpa"] >= 3.5]

# Bài 2: Dict từ zip
info = dict(zip(names, ages))
# Hoặc: {name: age for name, age in zip(names, ages)}

# Bài 3: Built-in max()
max_score = max(scores)

# Bài 4: So sánh None dùng 'is'
x = None
if x is None:
    print("x is None")


if __name__ == "__main__":
    print("result:", result)
    print("info:", info)
    print("max_score:", max_score)

    # Bonus: min, sorted
    min_score = min(scores)
    sorted_scores = sorted(scores, reverse=True)
    print("min_score:", min_score)
    print("sorted (desc):", sorted_scores)
