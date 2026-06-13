# Coding Methodology Demo — Python

## Mục đích
Demo code cho bài giảng "Coding Methodology in Python v2.0 — AI Era".
Mỗi file tương ứng với một hoặc nhiều slides trong bài giảng.

## Công nghệ đang dùng
- Python 3.12
- pytest (testing)
- ruff (linting + formatting)
- mypy (type checking — optional)

## Quy ước trong project này
- Tên hàm & biến: snake_case
- Tên class: PascalCase
- Hằng số: UPPER_CASE
- Không dùng print() trong production code — dùng logging
- Mọi public function cần type hints đầy đủ
- Docstring: Google-style

## Cấu trúc thư mục
- part1_clean_code/   → PEP-8, naming, type hints, docstrings
- part2_pythonic/     → comprehensions, context managers, slicing
- part3_principles/   → DRY, KISS, YAGNI, defensive, SoC, logging
- part4_ai_era/       → TDD, prompt engineering, security risks
- exercises/          → bài tập + đáp án
- tests/              → pytest tests

## Lệnh hay dùng
```bash
# Chạy một file cụ thể
python part1_clean_code/01_naming_conventions.py

# Chạy tất cả tests
pytest tests/ -v
pytest part4_ai_era/01_tdd_specification.py -v

# Lint + format
ruff check .
ruff format .
```

## Lưu ý khi thêm code mới
- Mỗi file phải có block `if __name__ == "__main__":` để chạy demo độc lập
- Code trong `_bad` functions là intentional anti-patterns — đừng "fix" chúng
- Comments bằng tiếng Việt để khớp với bài giảng
