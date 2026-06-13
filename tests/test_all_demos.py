# Tests cho toàn bộ demo code
# Chạy: pytest tests/ -v
#
# Lưu ý: import dùng importlib vì các file demo có tên bắt đầu bằng số

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent


def load_module(rel_path: str, alias: str):
    """Load một Python file theo đường dẫn tương đối từ ROOT."""
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(alias, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[alias] = module
    spec.loader.exec_module(module)
    return module


# ─── Part 1: Type hints & docstrings ─────────────────────────────────────────


@pytest.fixture(scope="module")
def m_type_hints():
    return load_module("part1_clean_code/02_type_hints_docstrings.py", "type_hints")


def test_bmi_normal(m_type_hints):
    result = m_type_hints.calculate_bmi(height_cm=170, weight_kg=70)
    assert result["category"] == "Bình thường"
    assert result["bmi"] == 24.22


def test_bmi_underweight(m_type_hints):
    result = m_type_hints.calculate_bmi(height_cm=170, weight_kg=45)
    assert result["category"] == "Thiếu cân"
    assert result["bmi"] < 18.5


def test_bmi_raises_on_zero_height(m_type_hints):
    with pytest.raises(ValueError):
        m_type_hints.calculate_bmi(height_cm=0, weight_kg=70)


def test_bmi_raises_on_negative_weight(m_type_hints):
    with pytest.raises(ValueError):
        m_type_hints.calculate_bmi(height_cm=170, weight_kg=-5)


# ─── Part 2: Slicing & Unpacking ─────────────────────────────────────────────


def test_slicing_operations():
    data = [10, 20, 30, 40, 50, 60]
    assert data[:3] == [10, 20, 30]
    assert data[-2:] == [50, 60]
    assert data[::2] == [10, 30, 50]
    assert data[::-1] == [60, 50, 40, 30, 20, 10]


def test_unpacking():
    data = [10, 20, 30, 40, 50, 60]
    first, *middle, last = data
    assert first == 10
    assert last == 60
    assert middle == [20, 30, 40, 50]


def test_swap():
    a, b = 1, 2
    a, b = b, a
    assert a == 2
    assert b == 1


def test_comprehension_list():
    numbers = [1, 2, 3, 4, 5, 6]
    result = [n**2 for n in numbers if n % 2 == 0]
    assert result == [4, 16, 36]


def test_comprehension_dict():
    names = ["Alice", "Bob", "Charlie"]
    result = {name: len(name) for name in names}
    assert result == {"Alice": 5, "Bob": 3, "Charlie": 7}


def test_comprehension_set_unique_domains():
    emails = ["a@gmail.com", "b@company.com", "c@gmail.com"]
    domains = {e.split("@")[1] for e in emails}
    assert domains == {"gmail.com", "company.com"}


# ─── Part 3: KISS ────────────────────────────────────────────────────────────


@pytest.fixture(scope="module")
def m_yagni_kiss():
    return load_module("part3_principles/02_yagni_kiss.py", "yagni_kiss")


def test_is_even(m_yagni_kiss):
    assert m_yagni_kiss.is_even(0) is True
    assert m_yagni_kiss.is_even(2) is True
    assert m_yagni_kiss.is_even(3) is False
    assert m_yagni_kiss.is_even(-4) is True


def test_apply_discount(m_yagni_kiss):
    fn = m_yagni_kiss.apply_discount
    assert fn(100_000, "gold") == 80_000
    assert fn(100_000, "member") == 90_000
    assert fn(100_000, "guest") == 100_000


# ─── Part 3: Defensive Programming ──────────────────────────────────────────


@pytest.fixture(scope="module")
def m_defensive():
    return load_module("part3_principles/03_defensive_boundary.py", "defensive")


def test_divide_normal(m_defensive):
    assert m_defensive.divide(10, 2) == 5.0


def test_divide_by_zero_raises(m_defensive):
    with pytest.raises(ValueError, match="Không thể chia cho 0"):
        m_defensive.divide(10, 0)


def test_divide_wrong_type_raises(m_defensive):
    with pytest.raises(TypeError):
        m_defensive.divide("a", 2)


def test_handle_registration_valid(m_defensive):
    user = m_defensive.handle_registration("alice@example.com", "28")
    assert user["email"] == "alice@example.com"
    assert user["age"] == 28


def test_handle_registration_invalid_email(m_defensive):
    with pytest.raises(ValueError):
        m_defensive.handle_registration("not-an-email", "25")


def test_handle_registration_invalid_age(m_defensive):
    with pytest.raises(ValueError):
        m_defensive.handle_registration("alice@example.com", "abc")


# ─── Part 4: TDD ─────────────────────────────────────────────────────────────


@pytest.fixture(scope="module")
def m_tdd():
    return load_module("part4_ai_era/01_tdd_specification.py", "tdd")


def test_tdd_bmi_normal(m_tdd):
    result = m_tdd.calculate_bmi(height_cm=170, weight_kg=70)
    assert result["category"] == "Bình thường"
    assert 24 <= result["bmi"] <= 25


def test_tdd_bmi_underweight(m_tdd):
    result = m_tdd.calculate_bmi(height_cm=170, weight_kg=45)
    assert result["category"] == "Thiếu cân"


def test_tdd_bmi_overweight(m_tdd):
    result = m_tdd.calculate_bmi(height_cm=160, weight_kg=80)
    assert result["category"] == "Thừa cân"


def test_tdd_bmi_invalid_height(m_tdd):
    with pytest.raises(ValueError, match="Chiều cao phải dương"):
        m_tdd.calculate_bmi(height_cm=0, weight_kg=70)


def test_tdd_bmi_invalid_weight(m_tdd):
    with pytest.raises(ValueError, match="Cân nặng phải dương"):
        m_tdd.calculate_bmi(height_cm=170, weight_kg=0)


def test_tdd_bmi_rounds_to_2_decimals(m_tdd):
    result = m_tdd.calculate_bmi(height_cm=175, weight_kg=73)
    bmi_str = str(result["bmi"])
    decimal_part = bmi_str.split(".")[-1] if "." in bmi_str else ""
    assert len(decimal_part) <= 2


# ─── Exercises ────────────────────────────────────────────────────────────────


@pytest.fixture(scope="module")
def m_ex3():
    return load_module("exercises/ex3_dry_kiss_after.py", "ex3")


def test_exercise3_greet_vi(m_ex3, capsys):
    m_ex3.greet("Alice", "vi")
    captured = capsys.readouterr()
    assert "Xin chào, Alice!" in captured.out


def test_exercise3_greet_en(m_ex3, capsys):
    m_ex3.greet("Bob", "en")
    captured = capsys.readouterr()
    assert "Hello, Bob!" in captured.out


def test_exercise3_greet_invalid_lang(m_ex3):
    with pytest.raises(ValueError, match="Ngôn ngữ không hỗ trợ"):
        m_ex3.greet("Alice", "klingon")


def test_exercise3_is_even(m_ex3):
    assert m_ex3.is_even(4) is True
    assert m_ex3.is_even(7) is False
