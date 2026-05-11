import timeit
import random

# 1. Сортування вставками (Insertion Sort)
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# 2. Сортування злиттям (Merge Sort)
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
    return arr

# 3. Вбудоване сортування Python (Timsort)
def python_builtin_sort(arr):
    return sorted(arr)

def run_performance_tests():
    # Тестові розміри масивів
    sizes = [1000, 5000, 10000]
    
    print(f"{'Алгоритм':<20} | {'Розмір масиву':<15} | {'Час (секунди)'}")
    print("-" * 55)
    
    for size in sizes:
        # Генеруємо випадковий масив чисел
        test_data = [random.randint(0, 100000) for _ in range(size)]
        
        # Insertion Sort (працює повільно на великих масивах, O(n^2))
        time_insertion = timeit.timeit(lambda: insertion_sort(test_data.copy()), number=1)
        print(f"{'Insertion Sort':<20} | {size:<15} | {time_insertion:.5f}")
        
        # Merge Sort (O(n log n))
        time_merge = timeit.timeit(lambda: merge_sort(test_data.copy()), number=1)
        print(f"{'Merge Sort':<20} | {size:<15} | {time_merge:.5f}")
        
        # Вбудований Timsort (Високооптимізований O(n log n) на C)
        time_timsort = timeit.timeit(lambda: python_builtin_sort(test_data.copy()), number=1)
        print(f"{'Timsort (Вбудований)':<20} | {size:<15} | {time_timsort:.5f}")
        print("-" * 55)

if __name__ == "__main__":
    run_performance_tests()