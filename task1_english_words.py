# Константи стану комірки
EMPTY = None
DELETED = "__DEL__"


class ClosedHashTableStr:
    """Хеш-таблиця для рядків (слів англійської мови).
    Реалізує закрите хешування з лінійним пробуванням."""

    def __init__(self, size):
        self.size = size
        self.table = [EMPTY] * self.size   # масив слів
        self.used = [False] * self.size    # прапори зайнятості
        self.count = 0                     # кількість елементів

    # ── Хеш-функція ──────────────────────────────────────────
    def hash(self, word: str) -> int:
        """Сума кодів символів слова (нижній регістр) за модулем розміру таблиці."""
        return sum(ord(c) for c in word.lower()) % self.size

    # ── Вставка ──────────────────────────────────────────────
    def insert(self, word: str) -> bool:
        """Вставляє слово в таблицю. Повертає True якщо успішно."""
        if self.count >= self.size:
            print("  [!] Таблиця переповнена.")
            return False

        bucket = self.hash(word)
        start = bucket

        # Лінійне пробування: шукаємо вільну або видалену комірку
        while self.used[bucket]:
            if self.table[bucket].lower() == word.lower():
                return False  # дублікат — не вставляємо
            bucket = (bucket + 1) % self.size
            if bucket == start:
                return False  # таблиця повна

        self.table[bucket] = word
        self.used[bucket] = True
        self.count += 1
        return True

    # ── Пошук ────────────────────────────────────────────────
    def find(self, word: str) -> tuple:
        """Шукає слово. Повертає (знайдено: bool, кількість порівнянь: int)."""
        bucket = self.hash(word)
        start = bucket
        comparisons = 0

        while self.table[bucket] is not EMPTY:
            if self.used[bucket]:
                comparisons += 1
                if self.table[bucket].lower() == word.lower():
                    return True, comparisons
            bucket = (bucket + 1) % self.size
            if bucket == start:
                break

        return False, comparisons

    # ── Видалення ─────────────────────────────────────────────
    def delete(self, word: str) -> bool:
        """Видаляє слово з таблиці. Повертає True якщо знайдено та видалено."""
        bucket = self.hash(word)
        start = bucket

        while self.table[bucket] is not EMPTY:
            if self.used[bucket] and self.table[bucket].lower() == word.lower():
                self.used[bucket] = False
                self.table[bucket] = DELETED
                self.count -= 1
                return True
            bucket = (bucket + 1) % self.size
            if bucket == start:
                break
        return False

    # ── Виведення ─────────────────────────────────────────────
    def display(self):
        """Виводить вміст хеш-таблиці на екран."""
        print("\n╔══════════════════════════════════╗")
        print("║       Хеш-таблиця (слова)        ║")
        print("╠═══════╦══════════╦═══════════════╣")
        print("║ Індекс║ Зайнята? ║ Слово         ║")
        print("╠═══════╬══════════╬═══════════════╣")
        for i in range(self.size):
            if self.table[i] is EMPTY:
                val = "—"
                status = "Ні"
            elif self.table[i] == DELETED:
                val = "[видалено]"
                status = "Ні"
            else:
                val = self.table[i]
                status = "Так"
            print(f"║  {i:3d}  ║   {status:6s}   ║ {val:<13s} ║")
        print("╚═══════╩══════════╩═══════════════╝")
        print(f"  Заповнено: {self.count}/{self.size} "
              f"(коефіцієнт = {self.count/self.size:.2f})")

    # ── Аналіз розподілу ──────────────────────────────────────
    def analyze_distribution(self, words: list):
        """Визначає найкращий і найгірший варіант розподілу."""
        hash_values = [self.hash(w) for w in words]
        from collections import Counter
        freq = Counter(hash_values)

        collisions = sum(v - 1 for v in freq.values() if v > 1)
        unique_buckets = len(freq)
        max_chain = max(freq.values())

        print("\n── Аналіз розподілу ──────────────────────────")
        print(f"  Всього слів:       {len(words)}")
        print(f"  Унікальних бакетів: {unique_buckets}")
        print(f"  Кількість колізій:  {collisions}")
        print(f"  Максимум у бакеті:  {max_chain}")

        if max_chain == 1:
            print("  → НАЙКРАЩИЙ варіант: жодних колізій!")
        elif collisions > len(words) // 2:
            print("  → НАЙГІРШИЙ варіант: багато колізій.")
        else:
            print("  → Середній варіант розподілу.")

        print("\n  Частота бакетів (індекс: кількість слів):")
        for bucket, cnt in sorted(freq.items()):
            bar = "█" * cnt
            print(f"    [{bucket:3d}]: {bar} ({cnt})")
        print("──────────────────────────────────────────────")


# ======================== СЛОВА ДЛЯ ТЕСТУ ========================
ENGLISH_WORDS = [
    "apple", "banana", "cherry", "dragon", "elephant",
    "falcon", "garden", "harbor", "island", "jungle",
    "kettle", "lemon", "mango", "noodle", "orange",
    "planet", "quartz", "rabbit", "silver", "tiger",
    "umbrella", "violet", "walnut", "xenon", "yellow",
    "zebra", "bridge", "castle", "desert", "engine"
]


# ======================== ГОЛОВНА ПРОГРАМА ========================
def main():
    print("=" * 55)
    print("  ЗАВДАННЯ 1 | Варіант 3: Слова англійської мови")
    print("  Метод: Закрите хешування (лінійне пробування)")
    print("=" * 55)

    # ── Параметри таблиці ──
    print(f"\nДоступні слова ({len(ENGLISH_WORDS)} штук):")
    print("  " + ", ".join(ENGLISH_WORDS))

    n = int(input(f"\nСкільки слів завантажити? (1–{len(ENGLISH_WORDS)}): "))
    n = max(1, min(n, len(ENGLISH_WORDS)))

    table_size = int(input("Введіть розмір хеш-таблиці (рекомендовано просте число): "))

    words_to_load = ENGLISH_WORDS[:n]

    ht = ClosedHashTableStr(table_size)

    # ── Вставка ──
    print("\n── Вставка слів у таблицю ─────────────────────")
    for word in words_to_load:
        h = ht.hash(word)
        ok = ht.insert(word)
        status = "✓" if ok else "✗ (дублікат або повна)"
        print(f"  {word:12s} → хеш={h:3d}  {status}")

    # ── Виведення таблиці ──
    ht.display()

    # ── Аналіз ──
    ht.analyze_distribution(words_to_load)

    # ── Пошук ──
    print("\n── Пошук слова ────────────────────────────────")
    search = input("Введіть слово для пошуку: ").strip()
    found, cmps = ht.find(search)
    if found:
        print(f"  ✓ Слово '{search}' знайдено ({cmps} порівнянь).")
    else:
        print(f"  ✗ Слово '{search}' не знайдено ({cmps} порівнянь).")

    # ── Порівняння для різних розмірів таблиці ──
    print("\n── Порівняння колізій для різних розмірів таблиці ──")
    print(f"  {'Розмір':>8} | {'Колізії':>8} | {'Коеф. заповн.':>14}")
    print("  " + "-" * 38)
    for sz in [7, 11, 13, 17, 19, 23, 29, 31]:
        temp = ClosedHashTableStr(sz)
        for w in words_to_load:
            temp.insert(w)
        from collections import Counter
        freq = Counter(temp.hash(w) for w in words_to_load)
        cols = sum(v - 1 for v in freq.values() if v > 1)
        ratio = len(words_to_load) / sz
        print(f"  {sz:>8} | {cols:>8} | {ratio:>14.2f}")

    # ── Видалення ──
    print("\n── Видалення слова ────────────────────────────")
    del_word = input("Введіть слово для видалення: ").strip()
    if ht.delete(del_word):
        print(f"  ✓ Слово '{del_word}' видалено.")
    else:
        print(f"  ✗ Слово '{del_word}' не знайдено.")
    ht.display()


if __name__ == "__main__":
    main()