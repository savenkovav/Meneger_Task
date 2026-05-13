from datetime import date
from typing import Optional, Dict

# ==================== Основное задание: класс Task и управление задачами ====================

class Task:
    """Класс, представляющий отдельную задачу."""
    def __init__(self, description: str, due_date: date):
        """
        Инициализация задачи.
        :param description: описание задачи
        :param due_date: срок выполнения (объект date)
        """
        self.description = description
        self.due_date = due_date
        self.completed = False   # статус: выполнено / не выполнено

    def mark_completed(self):
        """Отметить задачу как выполненную."""
        self.completed = True

    def __str__(self):
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.description} (срок: {self.due_date})"


# Функции для управления коллекцией задач
def add_task(tasks: list, description: str, due_date: date) -> None:
    """Добавить новую задачу в список."""
    tasks.append(Task(description, due_date))

def mark_task_completed(tasks: list, index: int) -> bool:
    """
    Отметить задачу по индексу как выполненную.
    Возвращает True, если индекс корректен, иначе False.
    """
    if 0 <= index < len(tasks):
        tasks[index].mark_completed()
        return True
    return False

def list_current_tasks(tasks: list) -> list:
    """Вернуть список не выполненных задач."""
    return [task for task in tasks if not task.completed]

def print_current_tasks(tasks: list) -> None:
    """Вывести на экран список не выполненных задач."""
    current = list_current_tasks(tasks)
    if not current:
        print("Нет текущих (не выполненных) задач.")
    else:
        print("Текущие задачи:")
        for i, task in enumerate(current):
            print(f"{i+1}. {task}")


# ==================== Дополнительное задание: класс Store ====================

class Store:
    """Класс для представления магазина сети."""
    def __init__(self, name: str, address: str):
        """
        Конструктор магазина.
        :param name: название магазина
        :param address: адрес магазина
        """
        self.name = name
        self.address = address
        self.items: Dict[str, float] = {}   # товар -> цена

    def add_item(self, item_name: str, price: float) -> None:
        """Добавить товар в ассортимент."""
        self.items[item_name] = price

    def remove_item(self, item_name: str) -> bool:
        """
        Удалить товар из ассортимента.
        Возвращает True, если товар был удалён, иначе False.
        """
        if item_name in self.items:
            del self.items[item_name]
            return True
        return False

    def get_price(self, item_name: str) -> Optional[float]:
        """
        Получить цену товара по названию.
        Если товар отсутствует, возвращает None.
        """
        return self.items.get(item_name)

    def update_price(self, item_name: str, new_price: float) -> bool:
        """
        Обновить цену товара.
        Возвращает True, если товар существовал, иначе False.
        """
        if item_name in self.items:
            self.items[item_name] = new_price
            return True
        return False

    def __str__(self):
        return f"Магазин '{self.name}', адрес: {self.address}"


# ==================== Демонстрация работы ====================

if __name__ == "__main__":
    # ----- Демонстрация управления задачами -----
    print("=== Управление задачами ===")
    my_tasks = []
    add_task(my_tasks, "Купить молоко", date(2026, 5, 20))
    add_task(my_tasks, "Сдать отчёт", date(2026, 5, 15))
    add_task(my_tasks, "Позвонить врачу", date(2026, 5, 18))

    print_current_tasks(my_tasks)

    print("\nОтмечаем задачу 'Сдать отчёт' как выполненную...")
    mark_task_completed(my_tasks, 1)  # индекс 1 (вторая задача)

    print_current_tasks(my_tasks)

    # ----- Демонстрация работы магазинов -----
    print("\n=== Управление магазинами ===")
    # Создаём три магазина
    store1 = Store("Пятёрочка", "ул. Ленина, 10")
    store2 = Store("Перекрёсток", "пр. Мира, 25")
    store3 = Store("Магнит", "ул. Гагарина, 3")

    # Добавляем товары в каждый
    store1.add_item("apples", 0.5)
    store1.add_item("bananas", 0.75)
    store1.add_item("bread", 0.9)

    store2.add_item("milk", 1.2)
    store2.add_item("cheese", 3.5)

    store3.add_item("potatoes", 0.4)
    store3.add_item("onions", 0.6)
    store3.add_item("carrots", 0.55)

    # Тестируем методы на store1
    print(store1)
    print("Товары и цены:", store1.items)

    # Добавление товара
    store1.add_item("oranges", 1.8)
    print("\nПосле добавления 'oranges':", store1.items)

    # Обновление цены
    store1.update_price("apples", 0.65)
    print("Цена apples обновлена:", store1.get_price("apples"))

    # Запрос цены существующего и отсутствующего товара
    print("Цена bananas:", store1.get_price("bananas"))
    print("Цена tea:", store1.get_price("tea"))   # None

    # Удаление товара
    store1.remove_item("bread")
    print("После удаления 'bread':", store1.items)

    # Проверка, что другие магазины не затронуты
    print(f"\n{store2.name} ассортимент:", store2.items)
    print(f"{store3.name} ассортимент:", store3.items)
