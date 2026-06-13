# Bài tập 2 — Pythonic Refactoring (Slide 49)
# NHIỆM VỤ: Chuyển code sau thành Pythonic

students = [
    {"name": "Alice", "gpa": 3.8},
    {"name": "Bob", "gpa": 3.2},
    {"name": "Charlie", "gpa": 3.6},
]
names = ["Anna", "Bob", "Charlie"]
ages = [25, 30, 35]
scores = [88, 72, 95, 61, 83]

# Bài 1: Lấy tên sinh viên có GPA >= 3.5, in hoa
result = []
for i in range(len(students)):
    if students[i]["gpa"] >= 3.5:
        result.append(students[i]["name"].upper())

# Bài 2: Tạo dict từ 2 list
info = {}
for i in range(len(names)):
    info[names[i]] = ages[i]

# Bài 3: Tìm điểm cao nhất
max_score = scores[0]
for s in scores[1:]:
    if s > max_score:
        max_score = s

# Bài 4: So sánh None sai cách
x = None
if x == None:
    print("x is None")

print("result:", result)
print("info:", info)
print("max_score:", max_score)
