"""Модель финансовой операции.

Операция — одна запись о доходе или расходе: тип, сумма, категория и дата.
"""

from dataclasses import asdict, dataclass
from datetime import datetime

INCOME = "income"    # доход
EXPENSE = "expense"  # расход

OPERATION_TYPES = (INCOME, EXPENSE)
DATE_FORMAT = "%Y-%m-%d"


@dataclass
class Operation:
    """Финансовая операция: доход или расход.

    Attributes:
        type: Тип операции: INCOME (доход) или EXPENSE (расход).
        amount: Сумма операции, положительное число.
        category: Категория (например, "Зарплата", "Продукты").
        date: Дата операции в формате "ГГГГ-ММ-ДД".
    """

    type: str
    amount: float
    category: str
    date: str

    def __post_init__(self):
        """Проверяет данные сразу после создания объекта."""
        if self.type not in OPERATION_TYPES:
            raise ValueError(f"Неизвестный тип операции: {self.type!r}. "
                             f"Допустимы: {', '.join(OPERATION_TYPES)}")
        if self.amount <= 0:
            raise ValueError("Сумма операции должна быть положительным числом")
        if not self.category.strip():
            raise ValueError("Категория не может быть пустой")
        # Приводит дату к формату ГГГГ-ММ-ДД; при неверной записи будет ValueError
        self.date = datetime.strptime(self.date, DATE_FORMAT).strftime(DATE_FORMAT)

    def describe(self):
        """Возвращает краткое описание операции для вывода в консоль."""
        kind = "Доход" if self.type == INCOME else "Расход"
        return f"{kind} {self.amount:.2f} — {self.category} ({self.date})"

    def to_dict(self):
        """Возвращает операцию в виде словаря (например, для сохранения в JSON)."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        """Создаёт операцию из словаря, прочитанного из JSON."""
        return cls(type=data["type"], amount=data["amount"],
                   category=data["category"], date=data["date"])
