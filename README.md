[English](README.en.md) | **Русский**

# app-template · freeCADelka

Шаблон инженерного приложения на Python. Демонстрация нормализует пробелы в обозначении:
`"  Балка   Б-1  "` → `Балка Б-1`. Никаких инженерных расчётов. Статус **experimental**.

Нажмите **Use this template** после публикации шаблона, выберите имя и обновите app.yaml,
pyproject.toml, README и CODEOWNERS. Добавьте ТЗ, архитектуру, тесты и ограничения по AGENTS.md.
Язык будущего приложения не ограничен Python; смените инструменты и CI под выбранный стек.

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.lock
.venv/Scripts/python -m pytest
.venv/Scripts/python -m ruff check .
.venv/Scripts/python tools/ecosystem.py validate .
.venv/Scripts/python -m build --no-isolation
.venv/Scripts/python -m twine check dist/*
```

На Linux/macOS используйте `.venv/bin/python`. Сборка не публикуется в PyPI.
Workflow release.yml создаёт проверяемый кандидат wheel/sdist по ручному запуску на main.
Официальная публикация выполняется владельцем после допуска в hub и независимого ревью;
автоматического привилегированного издателя в Bootstrap нет.

[Установка](docs/installation.md) · [Методика](docs/methodology.md) · [Ограничения](docs/limitations.md)
· [Участие](CONTRIBUTING.md) · [Безопасность](SECURITY.md). Лицензия Apache-2.0.
