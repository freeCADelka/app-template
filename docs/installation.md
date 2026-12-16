# Установка

Python 3.12+. Пользователь: `python -m pip install ./dist/freecadelka_example-0.1.0-py3-none-any.whl`.
Разработчик: создайте venv, установите `requirements-dev.lock` с `--require-hashes`,
выполните `python -m pytest`, затем `python -m build --no-isolation`.
Запуск без установки: `PYTHONPATH=src python -m freecadelka_example.cli "  КЖ  1 "`
(PowerShell: `$env:PYTHONPATH='src'`).
