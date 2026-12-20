"""Калькулятор личных финансов — консольное приложение.

Главный файл приложения. Запуск из корня проекта: python src/main.py
"""

from input_form import input_operation
from storage import FinanceStorage


def main():
    """Точка входа: запрашивает одну операцию у пользователя и сохраняет её."""
    storage = FinanceStorage()
    operation = input_operation()
    storage.add(operation)
    print(f"Операция сохранена: {operation.describe()}")


if __name__ == "__main__":
    main()
