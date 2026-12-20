"""Расчёт и вывод отчётов: баланс, статистика расходов, список операций."""

from collections import defaultdict

from storage import EXPENSE, INCOME


def total_income(operations):
    """Считает сумму всех доходов."""
    return sum(operation.amount for operation in operations if operation.type == INCOME)


def total_expense(operations):
    """Считает сумму всех расходов."""
    return sum(operation.amount for operation in operations if operation.type == EXPENSE)


def balance(operations):
    """Возвращает текущий баланс: сумма доходов минус сумма расходов."""
    return round(total_income(operations) - total_expense(operations), 2)


def expenses_by_category(operations):
    """Считает суммы расходов по категориям.

    Returns:
        dict: Словарь {категория: сумма}, отсортированный по убыванию суммы.
    """
    totals = defaultdict(float)
    for operation in operations:
        if operation.type == EXPENSE:
            totals[operation.category] += operation.amount
    return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))
