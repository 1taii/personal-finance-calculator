"""Ввод финансовой операции пользователем в консоли.

Все функции ввода проверяют данные и переспрашивают, пока не получат корректное значение.
"""

import math
from datetime import datetime

from storage import DATE_FORMAT, EXPENSE, INCOME, Operation

# Категории, которые предлагаются пользователю при вводе операции
DEFAULT_CATEGORIES = [
    "Зарплата", "Подработка", "Продукты", "Транспорт",
    "Жильё", "Развлечения", "Здоровье", "Другое",
]


def input_amount(prompt):
    """Запрашивает положительное число (сумму операции).

    Returns:
        float: Сумма, округлённая до копеек.
    """
    while True:
        value = input(prompt).strip().replace(",", ".")
        try:
            amount = float(value)
        except ValueError:
            print("  Введите число, например 1500 или 250.50")
            continue
        if not (math.isfinite(amount) and amount > 0):
            print("  Сумма должна быть положительным числом")
            continue
        return round(amount, 2)


def input_date(prompt):
    """Запрашивает дату в формате ГГГГ-ММ-ДД или ДД.ММ.ГГГГ.

    Если пользователь нажал Enter, не вводя дату, возвращается сегодняшняя дата.

    Returns:
        str: Дата в формате "ГГГГ-ММ-ДД".
    """
    while True:
        value = input(prompt).strip()
        if not value:
            return datetime.now().strftime(DATE_FORMAT)
        for date_format in (DATE_FORMAT, "%d.%m.%Y"):
            try:
                return datetime.strptime(value, date_format).strftime(DATE_FORMAT)
            except ValueError:
                continue
        print("  Введите дату в формате ГГГГ-ММ-ДД или ДД.ММ.ГГГГ, например 2026-12-20")


def input_category():
    """Показывает список категорий и возвращает выбранную или введённую вручную.

    Returns:
        str: Название категории.
    """
    print("Выберите категорию:")
    for number, name in enumerate(DEFAULT_CATEGORIES, start=1):
        print(f"  {number}. {name}")
    print("  0. Своя категория")
    while True:
        choice = input(f"Номер категории [1-{len(DEFAULT_CATEGORIES)}]: ").strip()
        if choice == "0":
            name = input("Название категории: ").strip()
            if name:
                return name
            print("  Категория не может быть пустой")
        elif choice.isdigit() and 1 <= int(choice) <= len(DEFAULT_CATEGORIES):
            return DEFAULT_CATEGORIES[int(choice) - 1]
        else:
            print(f"  Введите число от 0 до {len(DEFAULT_CATEGORIES)}")


def input_operation():
    """Запрашивает тип, сумму, категорию и дату и возвращает готовый объект Operation.

    Returns:
        Operation: Новая операция, введённая пользователем.
    """
    print("Тип операции: 1. Доход  2. Расход")
    while True:
        choice = input("Ваш выбор: ").strip()
        if choice == "1":
            operation_type = INCOME
            break
        if choice == "2":
            operation_type = EXPENSE
            break
        print("  Введите 1 (доход) или 2 (расход)")
    amount = input_amount("Сумма: ")
    category = input_category()
    date = input_date("Дата (ГГГГ-ММ-ДД или ДД.ММ.ГГГГ, пусто — сегодня): ")
    return Operation(type=operation_type, amount=amount, category=category, date=date)
