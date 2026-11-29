# КП № 4. Склад витратних матеріалів

**Варіант 8 · Принципи побудови програмних систем**

Склад приймає партії матеріалу, реєструє видачі у відділення та показує залишок за кодом матеріалу. Одиниця обліку в прикладі — штука. Залишок дорівнює сумі прийнятих кількостей мінус сума виданих. Дати надходять у методи параметрами.

## Діаграма класів UML

```mermaid
classDiagram
    class Material {
        +str code
        +str name
    }
    class Batch {
        +Material material
        +int quantity
        +date received_on
    }
    class Issue {
        +Material material
        +str department
        +int quantity
        +date issued_on
    }
    class Warehouse {
        -list~Batch~ _batches
        -list~Issue~ _issues
        +receive(material, quantity, received_on) Batch
        +issue(material, department, quantity, issued_on) Issue
        +balance(material) int
    }
    Warehouse "1" *-- "0..*" Batch : реєструє
    Warehouse "1" *-- "0..*" Issue : реєструє
    Batch "0..*" --> "1" Material : надходження
    Issue "0..*" --> "1" Material : видача
```

Композиція пов’язує склад із записами його журналу. Асоціація показує, що кожен запис стосується одного матеріалу. Кілька партій одного матеріалу формують спільний залишок. Видачу реєструємо за матеріалом і відділенням.

## Запуск у Windows

З кореня проєкту (Python 3.8 або новіший):

```powershell
py main.py
py -m pip install pytest
py -m pytest -q
```

Для модуля достатньо стандартної бібліотеки Python. Для тестів потрібен pytest і гілка tests або main після злиття pull request.

## Демонстрація

1. Прийняти дві партії шприців по 30 і 20 штук.
2. Видати 18 штук у хірургію. Спроба додатково видати 33 штуки викликає InsufficientStockError.
3. Перевірити залишок після обох спроб. Очікуваний результат — 32 штуки.

Перевірка кількості відбувається до запису видачі. Якщо запит дорівнює залишку, видача дозволена, а залишок стає нульовим.
