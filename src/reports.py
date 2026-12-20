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


def format_operations(operations):
    """Возвращает таблицу всех операций в виде списка строк."""
    lines = [f"{'#':<4} {'Дата':<12} {'Тип':<8} {'Категория':<14} {'Сумма':>12}"]
    for number, operation in enumerate(operations, start=1):
        kind = "Доход" if operation.type == INCOME else "Расход"
        sign = "+" if operation.type == INCOME else "-"
        lines.append(f"{number:<4} {operation.date:<12} {kind:<8} "
                     f"{operation.category:<14} {sign}{operation.amount:>11.2f}")
    return lines


def print_operations(operations):
    """Выводит таблицу всех операций или сообщение, если список пуст."""
    if not operations:
        print("Список операций пуст.")
        return
    print("\nСписок операций:")
    for line in format_operations(operations):
        print(line)


def print_balance(operations):
    """Выводит текущий баланс и суммы доходов и расходов."""
    print(f"\nТекущий баланс: {balance(operations):.2f}")
    print(f"  Доходы:  {total_income(operations):.2f}")
    print(f"  Расходы: {total_expense(operations):.2f}")


def print_category_statistics(operations):
    """Выводит расходы по категориям: сумму, долю и простую диаграмму."""
    print("\nРасходы по категориям:")
    total = total_expense(operations)
    if total == 0:
        print("  Расходов пока нет.")
        return
    for category, amount in expenses_by_category(operations).items():
        share = amount / total * 100
        # Один символ '#' соответствует примерно 5 % расходов
        bar = "#" * round(share / 5)
        print(f"  {category:<14}{amount:>11.2f}  {bar:<20}{share:5.1f}%")
