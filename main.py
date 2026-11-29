from datetime import date

from warehouse import InsufficientStockError, Material, Warehouse


def main():
    warehouse = Warehouse()
    syringe = Material("S01", "Шприц")
    day = date(2026, 11, 29)

    for quantity in (30, 20):
        batch = warehouse.receive(syringe, quantity, day)
        print(f"Прийнято партію: {batch.material.name}, {batch.quantity} шт.")

    issue = warehouse.issue(syringe, "Хірургія", 18, day)
    print(f"Видано у відділення «{issue.department}»: {issue.quantity} шт.")
    try:
        warehouse.issue(syringe, "Терапія", 33, day)
    except InsufficientStockError as error:
        print(f"Видачу відхилено. {error}")

    print(f"Залишок матеріалу «{syringe.name}»: {warehouse.balance(syringe)} шт.")


if __name__ == "__main__":
    main()
