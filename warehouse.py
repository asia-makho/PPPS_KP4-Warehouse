from dataclasses import dataclass
from datetime import date
from typing import List


class InsufficientStockError(ValueError):
    """Запитана кількість перевищує залишок матеріалу."""


@dataclass(frozen=True)
class Material:
    code: str
    name: str


@dataclass(frozen=True)
class Batch:
    material: Material
    quantity: int
    received_on: date


@dataclass(frozen=True)
class Issue:
    material: Material
    department: str
    quantity: int
    issued_on: date


def _check_quantity(quantity: int) -> None:
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Кількість має бути додатним цілим числом.")


class Warehouse:
    def __init__(self):
        self._batches: List[Batch] = []
        self._issues: List[Issue] = []

    def receive(self, material: Material, quantity: int, received_on: date) -> Batch:
        _check_quantity(quantity)
        batch = Batch(material, quantity, received_on)
        self._batches.append(batch)
        return batch

    def issue(self, material: Material, department: str, quantity: int, issued_on: date) -> Issue:
        _check_quantity(quantity)
        if not department.strip():
            raise ValueError("Вкажіть відділення.")
        available = self.balance(material)
        if quantity > available:
            raise InsufficientStockError(f"Запитано {quantity} шт., на складі {available} шт.")
        record = Issue(material, department, quantity, issued_on)
        self._issues.append(record)
        return record

    def balance(self, material: Material) -> int:
        received = sum(b.quantity for b in self._batches if b.material.code == material.code)
        issued = sum(i.quantity for i in self._issues if i.material.code == material.code)
        return received - issued
