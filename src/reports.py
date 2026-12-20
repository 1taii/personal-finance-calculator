"""Расчёт и вывод отчётов: баланс, статистика расходов, список операций."""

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
