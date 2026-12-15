class Product:
    def __init__(self, name, category, price, weight):
        self.name = name
        self.category = category
        self.price = float(price)
        self.weight = float(weight)

    def __repr__(self):
        return (
            f"{self.name} | Категория: {self.category} | "
            f"Цена: {self.price:.2f} | Вес: {self.weight:.2f}"
        )


class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)
        print(f"Товар '{product.name}' добавлен в корзину.")

    def remove_product(self, name):
        for i, p in enumerate(self.items):
            if p.name.lower() == name.lower():
                removed = self.items.pop(i)
                print(f"Товар '{removed.name}' удалён из корзины.")
                return
        print("Товар не найден в корзине.")

    def show_cart(self):
        if not self.items:
            print("Корзина пуста.")
            return
        print("\n--- Корзина ---")
        for i, p in enumerate(self.items, 1):
            print(f"{i}. {p}")

    def total_cost(self, discount_percent=0, tax_percent=0):
        total = sum(p.price for p in self.items)
        discount = total * discount_percent / 100
        after_discount = total - discount
        tax = after_discount * tax_percent / 100
        final = after_discount + tax
        print(
            f"Сумма без скидки: {total:.2f}\n"
            f"Скидка {discount_percent}%: -{discount:.2f}\n"
            f"Налог {tax_percent}%: +{tax:.2f}\n"
            f"Итого к оплате: {final:.2f}"
        )
        return final


# --- Алгоритмы сортировки ---
def _key_value(product, key):
    return getattr(product, key)


def bubble_sort(arr, key, reverse=False):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            left = _key_value(a[j], key)
            right = _key_value(a[j + 1], key)
            if (left < right and reverse) or (left > right and not reverse):
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
        print(f"Промежуточный этап (проход {i + 1}): {a}")
    return a


def insertion_sort(arr, key, reverse=False):
    a = arr.copy()
    for i in range(1, len(a)):
        current = a[i]
        j = i - 1
        while j >= 0:
            left = _key_value(a[j], key)
            cur = _key_value(current, key)
            if (left < cur and reverse) or (left > cur and not reverse):
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = current
        print(f"Промежуточный этап (шаг {i}): {a}")
    return a


def quick_sort(arr, key, reverse=False):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    pivot_val = _key_value(pivot, key)
    left, middle, right = [], [], []
    for x in arr:
        v = _key_value(x, key)
        if (v < pivot_val and not reverse) or (v > pivot_val and reverse):
            left.append(x)
        elif v == pivot_val:
            middle.append(x)
        else:
            right.append(x)
    return (
        quick_sort(left, key, reverse)
        + middle
        + quick_sort(right, key, reverse)
    )


def merge_sort(arr, key, reverse=False):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key, reverse)
    right = merge_sort(arr[mid:], key, reverse)
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        lv = _key_value(left[i], key)
        rv = _key_value(right[j], key)
        if (lv <= rv and not reverse) or (lv >= rv and reverse):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# --- Демонстрация / меню ---
def main():
    catalog = [
        Product("Хлеб", "Еда", 50, 0.5),
        Product("Молоко", "Еда", 80, 1.0),
        Product("Ноутбук", "Электроника", 50000, 2.5),
        Product("Футболка", "Одежда", 1200, 0.2),
        Product("Наушники", "Электроника", 3000, 0.3),
    ]

    cart = Cart()

    while True:
        print("\n--- МЕНЮ МАГАЗИНА ---")
        print("1. Показать каталог")
        print("2. Добавить товар в корзину")
        print("3. Удалить товар из корзины")
        print("4. Показать корзину")
        print("5. Отсортировать корзину")
        print("6. Посчитать итоговую стоимость (со скидкой и налогом)")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            print("\n--- Каталог ---")
            for i, p in enumerate(catalog, 1):
                print(f"{i}. {p}")
        elif choice == "2":
            try:
                idx = int(input("Введите номер товара из каталога: ")) - 1
                cart.add_product(catalog[idx])
            except (ValueError, IndexError):
                print("Некорректный номер товара.")
        elif choice == "3":
            name = input("Введите название товара для удаления: ")
            cart.remove_product(name)
        elif choice == "4":
            cart.show_cart()
        elif choice == "5":
            if not cart.items:
                print("Корзина пуста.")
                continue
            key = input("Сортировать по (price / weight / category): ").strip()
            if key not in ("price", "weight", "category"):
                print("Неверное поле сортировки.")
                continue
            order = input("По возрастанию? (y/n): ").strip().lower()
            reverse = order == "n"

            algo = input(
                "Алгоритм: 1-Bubble, 2-Insertion, 3-Quick, 4-Merge: "
            ).strip()
            if algo == "1":
                cart.items = bubble_sort(cart.items, key, reverse)
            elif algo == "2":
                cart.items = insertion_sort(cart.items, key, reverse)
            elif algo == "3":
                cart.items = quick_sort(cart.items, key, reverse)
            elif algo == "4":
                cart.items = merge_sort(cart.items, key, reverse)
            else:
                print("Неизвестный алгоритм.")
                continue
            print("Корзина отсортирована:")
            cart.show_cart()
        elif choice == "6":
            try:
                disc = float(input("Скидка, %: "))
                tax = float(input("Налог, %: "))
            except ValueError:
                print("Некорректные значения.")
                continue
            cart.total_cost(disc, tax)
        elif choice == "0":
            print("Выход.")
            break
        else:
            print("Неверный выбор.")


if __name__ == "__main__":
    main()