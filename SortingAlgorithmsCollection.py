def sort_descending(arr):
    n = len(arr)
    for i in range(n-1):
        for j in range(n-1-i):
            if arr[j] < arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def check_and_sort(arr):
    for i in range(len(arr)-1):
        if arr[i] < arr[i+1]:
            return sort_descending(arr.copy())
    return arr.copy()

def sort_even(arr):
    evens = []
    indices = []
    for i in range(len(arr)):
        if arr[i] % 2 == 0:
            evens.append(arr[i])
            indices.append(i)
    
    n = len(evens)
    for i in range(n-1):
        for j in range(n-1-i):
            if evens[j] > evens[j+1]:
                evens[j], evens[j+1] = evens[j+1], evens[j]
    
    result = arr.copy()
    for i, idx in enumerate(indices):
        result[idx] = evens[i]
    return result

def sort_odd_even(arr):
    result = arr.copy()
    
    odds = [result[i] for i in range(0, len(result), 2)]
    odds.sort()
    
    evens = [result[i] for i in range(1, len(result), 2)]
    evens.sort(reverse=True)
    
    for i in range(len(odds)):
        result[i*2] = odds[i]
    for i in range(len(evens)):
        result[i*2+1] = evens[i]
    
    return result

def remove_dup(arr):
    result = []
    for num in arr:
        if num not in result:
            result.append(num)
    while len(result) < len(arr):
        result.append(0)
    return result

def sort_120(arr):
    ones = [x for x in arr if x == 1]
    twos = [x for x in arr if x == 2] 
    zeros = [x for x in arr if x == 0]
    return ones + twos + zeros

def main():
    print("ОСНОВНЫЕ ЗАДАНИЯ:")
    
    arr1 = [4, 9, 7, 6, 2, 3]
    print(f"1) Исходный: {arr1}")
    print(f"   По убыванию: {sort_descending(arr1.copy())}")
    
    arr2 = [9, 7, 5, 3, 2]
    arr3 = [5, 3, 8, 1, 2]
    print(f"2) Упорядоченный: {check_and_sort(arr2)}")
    print(f"   Неупорядоченный: {check_and_sort(arr3)}")
    
    arr4 = [5, 2, 8, 1, 6, 4]
    print(f"3) Четные элементы: {sort_even(arr4.copy())}")
    
    print("\nДОПОЛНИТЕЛЬНЫЕ ЗАДАНИЯ:")
    
    arr5 = [30, 53, 11, 35, 17, 42]
    print(f"1) По позициям: {sort_odd_even(arr5.copy())}")
    
    arr6 = [1, 2, 2, 3, 4, 4, 5]
    print(f"2) Без дубликатов: {remove_dup(arr6.copy())}")
    
    arr7 = [1, 2, 0, 1, 0, 2, 1]
    print(f"3) 1,2,0: {sort_120(arr7)}")

if __name__ == "__main__":
    main()