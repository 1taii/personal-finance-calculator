"""Калькулятор личных финансов — консольное приложение.

Главный файл приложения: интерактивное меню, связывающее ввод, хранение и отчёты.
Запуск из корня проекта: python src/main.py
"""

import reports
from input_form import input_operation
from storage import FinanceStorage

MENU = """
=== Калькулятор личных финансов ===
1. Добавить операцию (доход или расход)
2. Показать все операции
3. Показать баланс
4. Статистика расходов по категориям
0. Выход
"""


def add_operation(storage):
    """Запрашивает операцию у пользователя и сохраняет её в хранилище."""
    operation = input_operation()
    storage.add(operation)
    print(f"Операция сохранена: {operation.describe()}")


def main():
    """Точка входа: цикл меню, который работает, пока пользователь не выберет выход."""
    storage = FinanceStorage()
    while True:
        print(MENU)
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            add_operation(storage)
        elif choice == "2":
            reports.print_operations(storage.get_all())
        elif choice == "3":
            reports.print_balance(storage.get_all())
        elif choice == "4":
            reports.print_category_statistics(storage.get_all())
        elif choice == "0":
            print("Работа завершена.")
            break
        else:
            print("Такого пункта нет. Введите число от 0 до 4.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nРабота прервана.")
