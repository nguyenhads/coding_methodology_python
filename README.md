# Coding Methodology in Python v2.0 — AI Era

Demo code cho bài giảng **"Coding Methodology in Python v2.0 — AI Era"** thuộc chương trình AIO 2025.

## Cấu trúc project

```
.
├── part1_clean_code/          # PEP-8, đặt tên, type hints, docstrings
│   ├── 01_naming_conventions.py
│   ├── 02_type_hints_docstrings.py
│   └── 03_formatting.py
│
├── part2_pythonic/            # Viết code Python theo chuẩn
│   ├── 01_comprehensions.py
│   ├── 02_context_managers.py
│   ├── 03_comparisons_underscore.py
│   └── 04_slicing_enumerate_zip.py
│
├── part3_principles/          # Nguyên tắc thiết kế phần mềm
│   ├── 01_dry.py
│   ├── 02_yagni_kiss.py
│   ├── 03_defensive_boundary.py
│   ├── 04_error_handling_logging.py
│   └── 05_separation_of_concerns.py
│
├── part4_ai_era/              # Lập trình trong kỷ nguyên AI
│   ├── 01_tdd_specification.py
│   ├── 02_security_risks.py
│   └── 03_prompt_good_vs_bad.py
│
├── exercises/                 # Bài tập + đáp án (before/after)
│   ├── ex1_pep8_{before,after}.py
│   ├── ex2_pythonic_{before,after}.py
│   └── ex3_dry_kiss_{before,after}.py
│
└── tests/
    └── test_all_demos.py
```

## Yêu cầu

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) hoặc pip

## Cài đặt

```bash
# Dùng uv (khuyến nghị)
uv venv && uv pip install -e ".[dev]"

# Hoặc dùng pip
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Sử dụng

```bash
# Chạy demo từng phần
python part1_clean_code/01_naming_conventions.py
python part2_pythonic/01_comprehensions.py
python part3_principles/01_dry.py
python part4_ai_era/01_tdd_specification.py

# Chạy toàn bộ tests
pytest tests/ -v

# Chạy tests TDD riêng
pytest part4_ai_era/01_tdd_specification.py -v

# Lint + format
ruff check .
ruff format .

# Type check
mypy .
```

## Nội dung bài giảng

| Part | Chủ đề | Nội dung chính |
|------|--------|----------------|
| 1 | Clean Code | PEP-8, đặt tên biến/hàm/class, type hints, Google-style docstrings |
| 2 | Pythonic | Comprehensions, context managers, slicing, enumerate, zip |
| 3 | Principles | DRY, KISS, YAGNI, defensive programming, logging, SoC |
| 4 | AI Era | TDD, security risks khi dùng AI, prompt engineering |

## Lưu ý

- Các hàm có hậu tố `_bad` là **anti-pattern có chủ đích** — không sửa.
- Comments bằng tiếng Việt để khớp với bài giảng.
- Mỗi file có thể chạy độc lập qua `if __name__ == "__main__":`.
