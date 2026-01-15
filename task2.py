from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    # 1) Перетворюємо словники у dataclass
    jobs: List[PrintJob] = []
    for j in print_jobs:
        jobs.append(PrintJob(j["id"], j["volume"], j["priority"], j["print_time"]))

    c = PrinterConstraints(constraints["max_volume"], constraints["max_items"])

    # 2) Сортуємо за пріоритетом (1 найвищий)
    jobs.sort(key=lambda x: x.priority)

    print_order = []
    total_time = 0
    i = 0

    # 3) Жадібно формуємо групи
    while i < len(jobs):
        group = []
        group_volume = 0.0

        # пробуємо напхати максимум у групу
        while i < len(jobs) and len(group) < c.max_items:
            job = jobs[i]

            # якщо задача влазить у поточну групу по об'єму — додаємо
            if group_volume + job.volume <= c.max_volume:
                group.append(job)
                group_volume += job.volume
                i += 1
            else:
                # якщо група порожня — задача занадто велика, друкуємо її окремо
                if len(group) == 0:
                    group.append(job)
                    group_volume += job.volume
                    i += 1
                # якщо група вже має елементи — завершуємо групу
                break

        # 4) Час групи = максимум часу в групі
        group_time = 0
        for job in group:
            if job.print_time > group_time:
                group_time = job.print_time

        total_time += group_time

        # 5) Додаємо ID в порядок друку
        for job in group:
            print_order.append(job.id)

    return {
        "print_order": print_order,
        "total_time": total_time
    }


# Тестування
def test_printing_optimization():
    # Тест 1: Моделі однакового пріоритету
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: Моделі різних пріоритетів
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},  # лабораторна
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},   # дипломна
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}   # особистий проєкт
    ]

    # Тест 3: Перевищення обмежень об'єму
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")

if __name__ == "__main__":
    test_printing_optimization()
