import random
import time


# Генерація масиву випадкових цілих чисел у діапазоні від -10 000 до 10 000
def generate_random_array(size):
    return [random.randint(-10000, 10000) for _ in range(size)]


# Допоміжна функція простого сортування (бульбашкою) — O(n^2)
# Використовуйте лише на малих масивах (до 10 000), інакше виконання займе години!
def bubble_sort_desc(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# СПОСІБ 1: Сортування масиву та вибір 6-го найбільшого елемента
def method_1_sort(arr):
    # Для швидкого тестування на 100 млн елементів використовується вбудоване сортування.
    # Якщо потрібно саме просте сортування для малих розмірів, замініть рядок нижче на:
    # sorted_arr = bubble_sort_desc(arr.copy())
    sorted_arr = sorted(arr, reverse=True)
    return sorted_arr[5]  # Індекс 5 відповідає 6-му елементу


# СПОСІБ 2: Підтримання відсортованого масиву з 6 найбільших елементів
def method_2_top6_array(arr):
    # Беремо перші 6 елементів і сортуємо їх за спаданням
    top6 = sorted(arr[:6], reverse=True)

    # Проходимо по решті масиву
    for num in arr[6:]:
        # Порівнюємо поточний елемент з останнім (найменшим серед 6 найбільших)
        if num > top6[5]:
            top6[5] = num
            # Вставляємо елемент на правильну позицію в масиві з 6 елементів
            i = 5
            while i > 0 and top6[i] > top6[i - 1]:
                top6[i], top6[i - 1] = top6[i - 1], top6[i]
                i -= 1

    return top6[5]


# СПОСІБ 3: 6-разовий пошук максимуму із заміною знайденого елемента на мінімально можливий
def method_3_six_max_passes(arr):
    # Працюємо з копією, щоб не зіпсувати вихідний масив для інших методів
    data = arr.copy()
    min_possible = -10001  # Менше за нижню межу діапазону (-10 000)
    sixth_max = None

    for _ in range(6):
        current_max = min_possible
        max_idx = -1
        for i in range(len(data)):
            if data[i] > current_max:
                current_max = data[i]
                max_idx = i
        sixth_max = current_max
        # "Витираємо" знайдений максимум, замінюючи його на мінімально можливе значення
        data[max_idx] = min_possible

    return sixth_max


# Функція для вимірювання часу роботи методу в мілісекундах
def measure_time_ms(func, arr):
    start_time = time.perf_counter()
    result = func(arr)
    end_time = time.perf_counter()
    elapsed_ms = round((end_time - start_time) * 1000)
    return elapsed_ms, result


# --- Основний блок тестування (45 перевірок) ---
if __name__ == "__main__":
    sizes = [10_000, 100_000, 1_000_000, 10_000_000, 100_000_000]
    runs_per_size = 3

    print(
        f"{'Розмір даних':<15} | {'Спосіб 1 (Сортування)':<25} | {'Спосіб 2 (Масив 6)':<25} | {'Спосіб 3 (6 максимумів)':<25}")
    print("-" * 98)

    for size in sizes:
        times_m1 = []
        times_m2 = []
        times_m3 = []

        for run in range(runs_per_size):
            # Генеруємо новий випадковий масив для кожного запуску
            test_data = generate_random_array(size)

            t1, res1 = measure_time_ms(method_1_sort, test_data)
            t2, res2 = measure_time_ms(method_2_top6_array, test_data)
            t3, res3 = measure_time_ms(method_3_six_max_passes, test_data)

            # Перевірка, що всі три способи знайшли однакове число
            assert res1 == res2 == res3, f"Помилка! Результати не збігаються: {res1}, {res2}, {res3}"

            times_m1.append(t1)
            times_m2.append(t2)
            times_m3.append(t3)

        # Обчислення середнього часу та форматування як у прикладі: "12 (12 14 10)"
        avg1 = round(sum(times_m1) / runs_per_size)
        avg2 = round(sum(times_m2) / runs_per_size)
        avg3 = round(sum(times_m3) / runs_per_size)

        col1 = f"{avg1} ({' '.join(map(str, times_m1))})"
        col2 = f"{avg2} ({' '.join(map(str, times_m2))})"
        col3 = f"{avg3} ({' '.join(map(str, times_m3))})"

        print(f"{size:<15} | {col1:<25} | {col2:<25} | {col3:<25}")