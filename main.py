import random
import time


def generate_random_array(size):
    return [random.randint(-10000, 10000) for _ in range(size)]



def bubble_sort_desc(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr



def method_1_sort(arr):

    sorted_arr = sorted(arr, reverse=True)
    return sorted_arr[5] 


def method_2_top6_array(arr):

    top6 = sorted(arr[:6], reverse=True)


    for num in arr[6:]:
        
        if num > top6[5]:
            top6[5] = num
          
            i = 5
            while i > 0 and top6[i] > top6[i - 1]:
                top6[i], top6[i - 1] = top6[i - 1], top6[i]
                i -= 1

    return top6[5]



def method_3_six_max_passes(arr):
    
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
    
        data[max_idx] = min_possible

    return sixth_max



def measure_time_ms(func, arr):
    start_time = time.perf_counter()
    result = func(arr)
    end_time = time.perf_counter()
    elapsed_ms = round((end_time - start_time) * 1000)
    return elapsed_ms, result


#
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
        
            test_data = generate_random_array(size)

            t1, res1 = measure_time_ms(method_1_sort, test_data)
            t2, res2 = measure_time_ms(method_2_top6_array, test_data)
            t3, res3 = measure_time_ms(method_3_six_max_passes, test_data)

            # Перевірка, що всі три способи знайшли однакове число
            assert res1 == res2 == res3, f"Помилка! Результати не збігаються: {res1}, {res2}, {res3}"

            times_m1.append(t1)
            times_m2.append(t2)
            times_m3.append(t3)

     
        avg1 = round(sum(times_m1) / runs_per_size)
        avg2 = round(sum(times_m2) / runs_per_size)
        avg3 = round(sum(times_m3) / runs_per_size)

        col1 = f"{avg1} ({' '.join(map(str, times_m1))})"
        col2 = f"{avg2} ({' '.join(map(str, times_m2))})"
        col3 = f"{avg3} ({' '.join(map(str, times_m3))})"

        print(f"{size:<15} | {col1:<25} | {col2:<25} | {col3:<25}")
