"""Модель финансовой операции и её хранение в JSON-файле.

Операция — одна запись о доходе или расходе: тип, сумма, категория и дата.
"""

import json
import os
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


class FinanceStorage:
    """Хранилище операций: список Operation, сохраняемый в JSON-файл."""

    def __init__(self, file_path="data/operations.json"):
        self.file_path = file_path
        self.operations = []
        self.load()

    def load(self):
        """Загружает операции из файла. Если файла нет, список остаётся пустым."""
        if not os.path.exists(self.file_path):
            self.operations = []
            return
        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        self.operations = [Operation.from_dict(item) for item in data]

    def save(self):
        """Сохраняет все операции в файл в формате JSON."""
        directory = os.path.dirname(self.file_path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump([operation.to_dict() for operation in self.operations],
                      file, ensure_ascii=False, indent=2)

    def add(self, operation):
        """Добавляет операцию в список и сразу сохраняет файл."""
        self.operations.append(operation)
        self.save()

    def get_all(self):
        """Возвращает список всех операций."""
        return self.operations
