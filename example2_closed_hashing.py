# Константи для позначення стану комірки
EMPTY = None   # комірка порожня (ніколи не містила елементів)
DELETED = "DEL"  # комірка звільнена після видалення


# Клас хеш-таблиці з відкритою адресацією (закрите хешування)
class ClosedHashTable:
    def __init__(self, size):
        self.size = size                     # розмір хеш-таблиці
        self.table = [EMPTY] * self.size     # масив елементів
        self.used = [False] * self.size      # масив прапорів зайнятості

    # Хеш-функція: залишок від ділення
    def hash(self, data):
        return data % self.size

    # Відстань від позиції a до b (по колу, зліва направо)
    def dist(self, a, b):
        return (b - a + self.size) % self.size

    # Вставка елемента в таблицю (лінійне пробування)
    def insert(self, data):
        bucket = self.hash(data)
        # Шукаємо вільну або видалену комірку
        while self.used[bucket] and self.table[bucket] != data:
            bucket = (bucket + 1) % self.size
        if not self.used[bucket]:
            self.used[bucket] = True
            self.table[bucket] = data

    # Пошук елемента в таблиці
    def find(self, data):
        bucket = self.hash(data)
        start = bucket
        comparisons = 0
        while self.used[bucket] or self.table[bucket] == DELETED:
            comparisons += 1
            if self.used[bucket] and self.table[bucket] == data:
                print(f"  Елемент {data} знайдено за {comparisons} порівнянь.")
                return True
            bucket = (bucket + 1) % self.size
            if bucket == start:
                break  # повне коло — елемента немає
        print(f"  Елемента {data} немає (перевірено {comparisons} порівнянь).")
        return False

    # Видалення елемента з таблиці
    def delete(self, data):
        bucket = self.hash(data)
        start = bucket
        while self.used[bucket] or self.table[bucket] == DELETED:
            if self.used[bucket] and self.table[bucket] == data:
                self.used[bucket] = False
                self.table[bucket] = DELETED  # позначаємо як видалений
                print(f"  Елемент {data} видалено.")
                return
            bucket = (bucket + 1) % self.size
            if bucket == start:
                break
        print(f"  Елемент {data} не знайдено.")

    # Виведення хеш-таблиці на екран
    def display(self):
        print("\nВиведення хеш-таблиці:")
        for i in range(self.size):
            status = "True" if self.used[i] else "False"
            value = self.table[i] if self.table[i] not in (EMPTY, DELETED) else 0
            print(f"  {i}: {status}:{value}")


# ======================== ГОЛОВНА ПРОГРАМА ========================
if __name__ == "__main__":
    import random

    print("=" * 50)
    print("  ЗАКРИТЕ ХЕШУВАННЯ — відкрита адресація")
    print("=" * 50)

    maxnum = int(input("Введіть кількість елементів: "))
    table_size = int(input("Введіть розмір хеш-таблиці: "))

    ht = ClosedHashTable(table_size)

    # Генерація випадкового масиву
    array = [random.randint(0, 999) for _ in range(maxnum)]

    print(f"\nЗгенерований масив:\n  {array}")

    # Заповнення хеш-таблиці
    for val in array:
        ht.insert(val)

    # Виведення хеш-таблиці
    ht.display()

    # Пошук елемента
    search_val = int(input("\nВведіть значення шуканого елемента: "))
    ht.find(search_val)

    # Очищення: видаляємо всі елементи
    print("\nОчищення хеш-таблиці (видалення всіх елементів):")
    for val in array:
        ht.delete(val)
    ht.display()