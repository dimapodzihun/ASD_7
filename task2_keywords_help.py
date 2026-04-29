# ============================================================
# Лабораторна робота №7 — Хешування даних
# Завдання 2 (підвищеної складності), завдання 3:
#   Хеш-таблиця зарезервованих слів мови програмування Python
#   з HELP-підказками для кожного слова.
#   Пошук підказки по введеному слову.
#   Додавання нового слова з підказкою + реструктуризація таблиці.
#   Порівняння ефективності для різної степені наповненості.
# Мова: Python
# ============================================================

# ── Зарезервовані слова Python з підказками (не менше 20) ──────
KEYWORDS = {
    "if":       "Умовний оператор. Виконує блок коду якщо умова True.\n"
                "  Синтаксис: if <умова>: <блок>",
    "else":     "Альтернативна гілка умовного оператора if.\n"
                "  Синтаксис: else: <блок>",
    "elif":     "Додаткова умова після if (else if).\n"
                "  Синтаксис: elif <умова>: <блок>",
    "for":      "Цикл по елементах послідовності.\n"
                "  Синтаксис: for <змінна> in <послідовність>: <блок>",
    "while":    "Цикл з умовою. Виконується поки умова True.\n"
                "  Синтаксис: while <умова>: <блок>",
    "def":      "Визначення функції.\n"
                "  Синтаксис: def <ім'я>(<параметри>): <блок>",
    "return":   "Повертає значення з функції і завершує її виконання.\n"
                "  Синтаксис: return <вираз>",
    "class":    "Визначення класу (тип даних, що об'єднує дані та методи).\n"
                "  Синтаксис: class <Ім'я>: <блок>",
    "import":   "Імпортує модуль або пакет.\n"
                "  Синтаксис: import <модуль>",
    "from":     "Імпортує конкретні імена з модуля.\n"
                "  Синтаксис: from <модуль> import <ім'я>",
    "try":      "Починає блок обробки виключень.\n"
                "  Синтаксис: try: <блок> except: <блок>",
    "except":   "Перехоплює виключення в блоці try.\n"
                "  Синтаксис: except <Тип>: <блок>",
    "finally":  "Виконується завжди після try/except.\n"
                "  Синтаксис: finally: <блок>",
    "with":     "Менеджер контексту. Автоматично звільняє ресурси.\n"
                "  Синтаксис: with <вираз> as <змінна>: <блок>",
    "lambda":   "Анонімна функція (одновиразова).\n"
                "  Синтаксис: lambda <параметри>: <вираз>",
    "and":      "Логічний оператор 'І'. True якщо обидва операнди True.\n"
                "  Приклад: x > 0 and x < 10",
    "or":       "Логічний оператор 'АБО'. True якщо хоча б один True.\n"
                "  Приклад: x == 0 or x == 1",
    "not":      "Логічний оператор заперечення. Інвертує булеве значення.\n"
                "  Приклад: not True → False",
    "in":       "Перевіряє наявність елемента в послідовності.\n"
                "  Приклад: 'a' in 'apple' → True",
    "is":       "Перевіряє ідентичність об'єктів (чи це той самий об'єкт).\n"
                "  Приклад: x is None",
    "None":     "Спеціальний об'єкт Python — відсутність значення (null).\n"
                "  Приклад: x = None",
    "True":     "Булеве значення 'істина'.\n"
                "  Приклад: is_active = True",
    "False":    "Булеве значення 'хиба'.\n"
                "  Приклад: is_active = False",
    "pass":     "Оператор-заглушка. Нічого не робить.\n"
                "  Використовується де синтаксис вимагає блок коду.",
    "break":    "Перериває виконання найближчого циклу.\n"
                "  Синтаксис: break",
    "continue": "Переходить до наступної ітерації циклу.\n"
                "  Синтаксис: continue",
    "global":   "Оголошує змінну глобальною всередині функції.\n"
                "  Синтаксис: global <ім'я>",
    "nonlocal": "Оголошує змінну з об'ємної функції (не глобальної).\n"
                "  Синтаксис: nonlocal <ім'я>",
    "yield":    "Повертає значення з генератора і призупиняє його.\n"
                "  Синтаксис: yield <вираз>",
    "assert":   "Перевіряє умову. При False викидає AssertionError.\n"
                "  Синтаксис: assert <умова>, <повідомлення>",
}

# Константа для видалених комірок
DELETED = "__DEL__"


# ══════════════════════════════════════════════════════════════
#  Клас хеш-таблиці для рядкових ключів (слово → підказка)
# ══════════════════════════════════════════════════════════════
class KeywordHashTable:
    """Хеш-таблиця ключових слів мови програмування.
    Реалізує закрите хешування з лінійним пробуванням."""

    def __init__(self, size: int):
        self.size = size
        # Кожна комірка: [ключ (слово), значення (підказка)] або None/DELETED
        self.table = [None] * self.size
        self.used  = [False] * self.size
        self.count = 0                      # кількість активних записів
        self.total_comparisons = 0          # лічильник порівнянь (для аналізу)

    # ── Хеш-функція ──────────────────────────────────────────
    def hash(self, keyword: str) -> int:
        """Поліноміальна хеш-функція рядка (base=31).
        Краща рівномірність ніж проста сума кодів."""
        h = 0
        base = 31
        for ch in keyword:
            h = (h * base + ord(ch)) % self.size
        return h

    # ── Вставка ──────────────────────────────────────────────
    def insert(self, keyword: str, help_text: str) -> bool:
        """Вставляє пару (ключове_слово, підказка). True — успішно."""
        if self.count >= self.size:
            return False   # таблиця повна

        bucket = self.hash(keyword)
        start  = bucket

        while self.used[bucket]:
            if self.table[bucket][0] == keyword:
                # Оновлюємо підказку якщо слово вже є
                self.table[bucket][1] = help_text
                return True
            bucket = (bucket + 1) % self.size
            if bucket == start:
                return False

        self.table[bucket] = [keyword, help_text]
        self.used[bucket]  = True
        self.count += 1
        return True

    # ── Пошук ────────────────────────────────────────────────
    def find(self, keyword: str) -> tuple:
        """Повертає (підказка | None, кількість_порівнянь)."""
        bucket = self.hash(keyword)
        start  = bucket
        cmps   = 0

        while self.table[bucket] is not None:
            if self.used[bucket]:
                cmps += 1
                self.total_comparisons += 1
                if self.table[bucket][0] == keyword:
                    return self.table[bucket][1], cmps
            bucket = (bucket + 1) % self.size
            if bucket == start:
                break

        return None, cmps

    # ── Видалення ─────────────────────────────────────────────
    def delete(self, keyword: str) -> bool:
        bucket = self.hash(keyword)
        start  = bucket

        while self.table[bucket] is not None:
            if self.used[bucket] and self.table[bucket][0] == keyword:
                self.used[bucket]  = False
                self.table[bucket] = DELETED
                self.count -= 1
                return True
            bucket = (bucket + 1) % self.size
            if bucket == start:
                break
        return False

    # ── Реструктуризація ──────────────────────────────────────
    def restructure(self, new_size: int) -> "KeywordHashTable":
        """Створює нову таблицю більшого розміру і переносить усі записи.
        Повертає нову таблицю."""
        new_table = KeywordHashTable(new_size)
        for i in range(self.size):
            if self.used[i] and self.table[i] not in (None, DELETED):
                new_table.insert(self.table[i][0], self.table[i][1])
        return new_table

    # ── Коефіцієнт заповнення ─────────────────────────────────
    @property
    def load_factor(self) -> float:
        return self.count / self.size

    # ── Виведення ─────────────────────────────────────────────
    def display(self, show_help: bool = False):
        """Виводить таблицю. show_help=True — показувати підказки повністю."""
        print("\n╔══════╦═══════════════╦══════════════════════════════════════╗")
        print( "║ Idx  ║ Слово         ║ Підказка (початок)                   ║")
        print( "╠══════╬═══════════════╬══════════════════════════════════════╣")
        for i in range(self.size):
            if self.used[i] and self.table[i] not in (None, DELETED):
                kw   = self.table[i][0]
                tip  = self.table[i][1].split('\n')[0][:38]
                print(f"║ {i:4d} ║ {kw:<13s} ║ {tip:<38s} ║")
        print( "╚══════╩═══════════════╩══════════════════════════════════════╝")
        print(f"  Записів: {self.count}/{self.size}  |  "
              f"Коефіцієнт заповнення: {self.load_factor:.2f}")


# ══════════════════════════════════════════════════════════════
#  Допоміжні функції
# ══════════════════════════════════════════════════════════════
def next_prime(n: int) -> int:
    """Повертає найближче просте число ≥ n (для розміру таблиці)."""
    def is_prime(x):
        if x < 2: return False
        for i in range(2, int(x**0.5)+1):
            if x % i == 0: return False
        return True
    while not is_prime(n):
        n += 1
    return n


def build_table(keywords: dict, load: float = 0.7) -> KeywordHashTable:
    """Будує таблицю з коефіцієнтом заповнення ≤ load."""
    size = next_prime(int(len(keywords) / load) + 1)
    ht = KeywordHashTable(size)
    for kw, tip in keywords.items():
        ht.insert(kw, tip)
    return ht


def compare_load_factors(keywords: dict):
    """Порівнює кількість порівнянь для різних ступенів наповненості."""
    print("\n── Порівняння ефективності (коефіцієнт заповнення) ──────────")
    print(f"  {'Розмір':>7} | {'Записів':>7} | {'К.запов.':>8} | "
          f"{'Порівнянь':>10} | {'Сер. на пошук':>14}")
    print("  " + "-" * 60)

    search_words = list(keywords.keys())[:10]  # шукаємо перші 10 слів

    for load_target in [0.3, 0.5, 0.7, 0.9]:
        size = next_prime(int(len(keywords) / load_target) + 1)
        ht = KeywordHashTable(size)
        for kw, tip in keywords.items():
            ht.insert(kw, tip)

        total = 0
        for w in search_words:
            _, c = ht.find(w)
            total += c
        avg = total / len(search_words)

        print(f"  {size:>7} | {ht.count:>7} | {ht.load_factor:>8.2f} | "
              f"{total:>10} | {avg:>14.2f}")


# ══════════════════════════════════════════════════════════════
#  ГОЛОВНА ПРОГРАМА
# ══════════════════════════════════════════════════════════════
def main():
    print("=" * 60)
    print("  ЗАВДАННЯ 2 | Ключові слова мови Python + HELP")
    print("  Хеш-таблиця | Закрите хешування (лінійне пробування)")
    print("=" * 60)

    # ── Побудова початкової таблиці ──
    ht = build_table(KEYWORDS, load=0.7)
    print(f"\nЗавантажено {ht.count} ключових слів Python.")
    print(f"Розмір таблиці: {ht.size}  |  "
          f"Коефіцієнт заповнення: {ht.load_factor:.2f}")

    # ── Виведення таблиці ──
    ht.display()

    # ── Головний цикл ──────────────────────────────────────────
    while True:
        print("\n" + "─" * 50)
        print("  Меню:")
        print("  1 — Пошук підказки (HELP) для слова")
        print("  2 — Додати нове ключове слово")
        print("  3 — Видалити слово")
        print("  4 — Показати всю таблицю")
        print("  5 — Реструктуризувати таблицю")
        print("  6 — Порівняти ефективність")
        print("  0 — Вихід")
        choice = input("  Ваш вибір: ").strip()

        # ── 1. Пошук HELP ──
        if choice == "1":
            word = input("  Введіть ключове слово: ").strip()
            help_text, cmps = ht.find(word)
            if help_text:
                print(f"\n  ═══ HELP: {word} ═══")
                print(f"  {help_text}")
                print(f"  (знайдено за {cmps} порівнянь)")
            else:
                print(f"  ✗ Слово '{word}' не знайдено ({cmps} порівнянь).")

        # ── 2. Додати нове слово ──
        elif choice == "2":
            new_word = input("  Нове ключове слово: ").strip()
            new_help = input("  Підказка (HELP): ").strip()
            if not new_word:
                print("  [!] Порожнє слово.")
                continue

            # Реструктуризація якщо заповнення > 75%
            if ht.load_factor > 0.75:
                old_size = ht.size
                new_size = next_prime(ht.size * 2)
                print(f"\n  [!] Коефіцієнт заповнення {ht.load_factor:.2f} > 0.75")
                print(f"  → Реструктуризація: {old_size} → {new_size} комірок")
                ht = ht.restructure(new_size)
                print(f"  ✓ Таблицю перебудовано. Новий розмір: {ht.size}")

            ok = ht.insert(new_word, new_help)
            if ok:
                print(f"  ✓ Слово '{new_word}' додано (хеш={ht.hash(new_word)}).")
            else:
                print(f"  ✗ Не вдалося додати '{new_word}'.")

        # ── 3. Видалення ──
        elif choice == "3":
            word = input("  Слово для видалення: ").strip()
            if ht.delete(word):
                print(f"  ✓ Слово '{word}' видалено.")
            else:
                print(f"  ✗ Слово '{word}' не знайдено.")

        # ── 4. Показати таблицю ──
        elif choice == "4":
            ht.display()

        # ── 5. Ручна реструктуризація ──
        elif choice == "5":
            try:
                new_size = int(input(f"  Новий розмір таблиці (поточний {ht.size}): "))
                new_size = next_prime(new_size)
                ht = ht.restructure(new_size)
                print(f"  ✓ Таблицю реструктуризовано. Розмір: {ht.size}, "
                      f"Коефіцієнт: {ht.load_factor:.2f}")
            except ValueError:
                print("  [!] Некоректне число.")

        # ── 6. Порівняння ──
        elif choice == "6":
            compare_load_factors(KEYWORDS)

        elif choice == "0":
            print("  До побачення!")
            break
        else:
            print("  [!] Невідома команда.")


if __name__ == "__main__":
    main()