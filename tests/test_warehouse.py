from datetime import date

import pytest

from warehouse import Batch, InsufficientStockError, Issue, Material, Warehouse


DAY = date(2026, 11, 29)
SYRINGE = Material("S01", "Шприц")
BANDAGE = Material("B01", "Бинт")


def test_receive_registers_batch():
    warehouse = Warehouse()
    assert warehouse.receive(SYRINGE, 10, DAY) == Batch(SYRINGE, 10, DAY)
    assert warehouse.balance(SYRINGE) == 10


def test_issue_records_department_and_quantity():
    warehouse = Warehouse()
    warehouse.receive(SYRINGE, 10, DAY)
    assert warehouse.issue(SYRINGE, "Хірургія", 3, DAY) == Issue(SYRINGE, "Хірургія", 3, DAY)
    assert warehouse.balance(SYRINGE) == 7


def test_balance_combines_batches_and_separates_materials():
    warehouse = Warehouse()
    warehouse.receive(SYRINGE, 5, DAY)
    warehouse.receive(SYRINGE, 7, DAY)
    warehouse.receive(BANDAGE, 20, DAY)
    warehouse.issue(SYRINGE, "Терапія", 9, DAY)
    assert warehouse.balance(SYRINGE) == 3
    assert warehouse.balance(BANDAGE) == 20


def test_one_above_balance_changes_nothing():
    warehouse = Warehouse()
    warehouse.receive(SYRINGE, 5, DAY)
    with pytest.raises(InsufficientStockError):
        warehouse.issue(SYRINGE, "Терапія", 6, DAY)
    assert warehouse.balance(SYRINGE) == 5


def test_issue_exact_balance():
    warehouse = Warehouse()
    warehouse.receive(SYRINGE, 5, DAY)
    warehouse.issue(SYRINGE, "Терапія", 5, DAY)
    assert warehouse.balance(SYRINGE) == 0


def test_empty_warehouse():
    assert Warehouse().balance(SYRINGE) == 0
