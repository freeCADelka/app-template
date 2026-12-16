import pytest
from freecadelka_example.cli import normalize_designation

@pytest.mark.parametrize(("source", "expected"), [("  Балка   Б-1  ", "Балка Б-1"), ("КЖ\t1", "КЖ 1"), ("A\u00a0B", "A B"), ("А-01", "А-01")])
def test_whitespace(source, expected):
    assert normalize_designation(source) == expected

@pytest.mark.parametrize("source", ["", " ", "A\x00B", "A\x1bB", "A\u202eB", "x" * 4097])
def test_invalid_input(source):
    with pytest.raises(ValueError):
        normalize_designation(source)

def test_idempotent():
    value = normalize_designation("  КР  балка Б-1 ")
    assert normalize_designation(value) == value
