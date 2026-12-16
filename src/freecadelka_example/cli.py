"""Normalize designation whitespace; no network, files, subprocesses or formulas."""
import argparse
import sys
import unicodedata

def normalize_designation(value: str) -> str:
    if len(value) > 4096:
        raise ValueError("Обозначение длиннее 4096 символов")
    if any(unicodedata.category(char).startswith("C") and char not in "\t\n\r" for char in value):
        raise ValueError("Управляющие символы не допускаются")
    result = " ".join(value.split())
    if not result:
        raise ValueError("Пустое обозначение")
    return result

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Нормализация пробелов; учебный пример freeCADelka")
    parser.add_argument("designation")
    args = parser.parse_args(argv)
    try:
        print(normalize_designation(args.designation))
        return 0
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
