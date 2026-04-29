# Клас вузла зв'язного списку
class Node:
    def __init__(self, data):
        self.data = data       # дані, що зберігаються у вузлі
        self.next = None       # посилання на наступний вузол


# Клас хеш-таблиці з методом ланцюжків (відкрите хешування)
class OpenHashTable:
    def __init__(self, size):
        self.size = size                    # розмір хеш-таблиці
        self.table = [None] * self.size     # масив заголовків списків

    # Хеш-функція: залишок від ділення на розмір таблиці
    def hash(self, data):
        return data % self.size

    # Вставка вузла на початок відповідного ланцюжка
    def insert(self, data):
        bucket = self.hash(data)
        new_node = Node(data)
        # Вставляємо новий вузол на початок списку
        new_node.next = self.table[bucket]
        self.table[bucket] = new_node

    # Пошук вузла зі значенням data
    def find(self, data):
        bucket = self.hash(data)
        current = self.table[bucket]
        while current is not None:
            if current.data == data:
                return True   # елемент знайдено
            current = current.next
        return False          # елемент не знайдено

    # Видалення вузла зі значенням data
    def delete(self, data):
        bucket = self.hash(data)
        current = self.table[bucket]
        prev = None
        while current is not None:
            if current.data == data:
                if prev is None:
                    # Видаляємо перший елемент списку
                    self.table[bucket] = current.next
                else:
                    prev.next = current.next
                print(f"Елемент {data} видалено.")
                return
            prev = current
            current = current.next
        print(f"Елемент {data} не знайдено.")

    # Виведення хеш-таблиці на екран
    def display(self):
        print("\nВиведення хеш-таблиці:")
        for i in range(self.size):
            print(f"  {i}: ", end="")
            current = self.table[i]
            while current is not None:
                print(f"{current.data} -> ", end="")
                current = current.next
            print("None")


# ======================== ГОЛОВНА ПРОГРАМА ========================
if __name__ == "__main__":
    import random

    print("=" * 50)
    print("  ВІДКРИТЕ ХЕШУВАННЯ — метод ланцюжків")
    print("=" * 50)

    maxnum = int(input("Введіть кількість елементів: "))
    table_size = int(input("Введіть розмір хеш-таблиці: "))

    ht = OpenHashTable(table_size)

    # Генерація випадкового масиву
    array = [random.randint(0, 999) for _ in range(maxnum)]

    print(f"\nЗгенерований масив:\n  {array}")

    # Заповнення хеш-таблиці
    for val in array:
        ht.insert(val)

    # Виведення хеш-таблиці
    ht.display()

    # Пошук елементів (у зворотньому порядку, як у прикладі з методички)
    print("\nПошук елементів масиву в хеш-таблиці:")
    for val in reversed(array):
        found = ht.find(val)
        print(f"  Елемент {val}: {'знайдено' if found else 'не знайдено'}")

    # Демонстрація видалення
    if array:
        del_val = array[0]
        print(f"\nВидалення елемента {del_val}:")
        ht.delete(del_val)
        ht.display()