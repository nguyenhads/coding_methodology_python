# Part 2 — Viết Code Pythonic
# Demo: Context Managers (Slide 16)

import json
import tempfile
from contextlib import contextmanager
from pathlib import Path

# ─── File: Không Pythonic ─────────────────────────────────────────────────────


def read_file_bad(path: str) -> str:
    file = open(path, "r", encoding="utf-8")
    content = file.read()
    file.close()  # Dễ quên, không chạy nếu có lỗi xảy ra
    return content


# ─── File: Pythonic ───────────────────────────────────────────────────────────


def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_json(path: str, data: dict) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def read_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# ─── Custom Context Manager ───────────────────────────────────────────────────


@contextmanager
def timer(label: str):
    """Đo thời gian thực thi của một block code."""
    import time

    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"{label}: {elapsed:.4f}s")


# ─── Nhiều context managers cùng lúc ─────────────────────────────────────────


def merge_files(input_path1: str, input_path2: str, output_path: str) -> None:
    with (
        open(input_path1) as f1,
        open(input_path2) as f2,
        open(output_path, "w") as out,
    ):
        out.write(f1.read())
        out.write(f2.read())


# ─── Chạy demo ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmpdir:
        data_path = Path(tmpdir) / "data.json"
        sample_data = {"name": "Alice", "score": 95, "active": True}

        write_json(str(data_path), sample_data)
        loaded = read_json(str(data_path))
        print("Ghi và đọc JSON:", loaded)

    with timer("Tính toán"):
        total = sum(i**2 for i in range(100_000))
    print(f"Kết quả: {total:,}")

    print("\nContext manager tự động dọn dẹp — không cần gọi close()")
