# Константа для позначення видаленої комірки
DELETED = "__DEL__"


class LetterHashTable:
    """Хеш-таблиця для підрахунку входжень букв у рядку.
    Ключ — буква, значення — кількість входжень.
    Реалізує закрите хешування з лінійним пробуванням."""

    def __init__(self, size: int = 53):
        self.size = size
        # Кожна комірка: [ключ (буква), значення (кількість)] або None
        self.table = [None] * self.size
        self.used = [False] * self.size
        self.count = 0

    # ── Хеш-функція ──────────────────────────────────────────
    def hash(self, letter: str) -> int:
        """Хеш-функція для одного символу: код символу % розмір таблиці."""
        return ord(letter.lower()) % self.size

    # ── Вставка / оновлення ───────────────────────────────────
    def insert_or_update(self, letter: str):
        """Якщо буква вже є — збільшує лічильник. Інакше — вставляє."""
        key = letter.lower()
        bucket = self.hash(key)
        start = bucket

        # Шукаємо існуючий запис або вільну комірку
        while self.used[bucket]:
            if self.table[bucket][0] == key:
                # Буква вже є — збільшуємо лічильник
                self.table[bucket][1] += 1
                return
            bucket = (bucket + 1) % self.size
            if bucket == start:
                print("  [!] Таблиця переповнена.")
                return

        # Нова буква
        self.table[bucket] = [key, 1]
        self.used[bucket] = True
        self.count += 1

    # ── Пошук ────────────────────────────────────────────────
    def find(self, letter: str) -> tuple:
        """Шукає букву. Повертає (count | None, порівнянь: int)."""
        key = letter.lower()
        bucket = self.hash(key)
        start = bucket
        comparisons = 0

        while self.table[bucket] is not None:
            if self.used[bucket]:
                comparisons += 1
                if self.table[bucket][0] == key:
                    return self.table[bucket][1], comparisons
            bucket = (bucket + 1) % self.size
            if bucket == start:
                break

        return None, comparisons

    # ── Виведення ─────────────────────────────────────────────
    def display(self):
        """Виводить вміст хеш-таблиці: індекс — буква — кількість входжень."""
        print("\n╔═══════╦════════╦═══════════╗")
        print("║ Індекс║ Буква  ║ Входжень  ║")
        print("╠═══════╬════════╬═══════════╣")
        for i in range(self.size):
            if self.used[i] and self.table[i] is not None:
                letter, cnt = self.table[i]
                bar = "▪" * min(cnt, 20)   # візуальна шкала
                print(f"║  {i:3d}  ║   {letter}    ║  {cnt:3d}  {bar:<20s} ║")
        print("╚═══════╩════════╩═══════════╝")
        print(f"  Унікальних букв: {self.count}")

    def display_sorted(self):
        """Виводить таблицю, відсортовану за кількістю входжень."""
        records = []
        for i in range(self.size):
            if self.used[i] and self.table[i] is not None:
                records.append(self.table[i])
        records.sort(key=lambda x: -x[1])

        print("\n── Рейтинг букв за кількістю входжень ──────────")
        print(f"  {'Буква':^8} {'Кількість':^10} {'Графік'}")
        print("  " + "-" * 50)
        for letter, cnt in records:
            bar = "█" * cnt
            print(f"  {letter.upper():^8} {cnt:^10} {bar}")
        print("─" * 55)


# ======================== ГОЛОВНА ПРОГРАМА ========================
def build_table_from_string(text: str, table_size: int = 53) -> LetterHashTable:
    """Будує хеш-таблицю з підрахунком букв рядка."""
    ht = LetterHashTable(size=table_size)
    for ch in text:
        if ch.isalpha():       # враховуємо тільки літери
            ht.insert_or_update(ch)
    return ht


def main():
    print("=" * 55)
    print("  ЗАВДАННЯ 2 | Підрахунок входжень букв у рядку")
    print("  Хеш-таблиця | Закрите хешування")
    print("=" * 55)

    # ── Введення рядка ──
    text = input("\nВведіть рядок: ")
    if not text.strip():
        print("Порожній рядок. Завершення.")
        return

    # ── Параметри таблиці ──
    table_size_input = input("Розмір хеш-таблиці (Enter = 53): ").strip()
    table_size = int(table_size_input) if table_size_input.isdigit() else 53

    # ── Побудова таблиці ──
    ht = build_table_from_string(text, table_size)

    print(f"\nАналізований рядок: \"{text}\"")
    print(f"Кількість символів: {len(text)}  |  Букв: {sum(1 for c in text if c.isalpha())}")

    # ── Виведення таблиці ──
    ht.display()

    # ── Рейтинг ──
    ht.display_sorted()

    # ── Пошук букви ──
    print("\n── Пошук букви ────────────────────────────────")
    while True:
        letter = input("Введіть букву для пошуку (або 'q' для виходу): ").strip()
        if letter.lower() == 'q':
            break
        if len(letter) != 1 or not letter.isalpha():
            print("  [!] Введіть одну літеру.")
            continue

        count, comparisons = ht.find(letter)
        if count is not None:
            print(f"  ✓ Буква '{letter.upper()}' зустрічається {count} раз(ів).")
            print(f"    Знайдено за {comparisons} порівнянь.")
        else:
            print(f"  ✗ Буква '{letter.upper()}' у рядку не зустрічається.")
            print(f"    Виконано {comparisons} порівнянь.")

    # ── Порівняння розмірів таблиці ──
    print("\n── Ефективність для різних розмірів таблиці ────")
    print(f"  {'Розмір':>8} | {'Унікал. букв':>13} | {'Коеф. заповн.':>14}")
    print("  " + "-" * 42)
    for sz in [29, 37, 47, 53, 59, 67, 97]:
        temp = build_table_from_string(text, sz)
        ratio = temp.count / sz
        print(f"  {sz:>8} | {temp.count:>13} | {ratio:>14.2f}")

    print("\nРобота завершена.")


if __name__ == "__main__":
    main()