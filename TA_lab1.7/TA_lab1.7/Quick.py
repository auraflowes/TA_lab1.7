#Швидке
import time

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

#Кращий випадок
my_l = list(range(0,20))

start = time.time()
my_l_best = quick_sort(my_l)
end = time.time()

print("Best case: ", (end - start) * 1000)

#Середній випадок
my_l = [1, 45, 76, 0, -56, 7, -34, 23, 56, 12, 34, 67, 89, 90, -12, -45, -67, -89, -90, 99]

start = time.time()
my_l_average = quick_sort(my_l)
end = time.time()

print("Average case: ", (end - start) * 1000)

#Гірший випадок

my_l = list(range(20, 0, -1))

start = time.time()
my_l_worst = quick_sort(my_l)
end = time.time()

print("Worst case: ", (end - start) * 1000)


