#Сортування Шелла
import time

#Кращий випадок
my_l = list(range(0,20))
n = len(my_l)

start = time.time()

gap = n // 2
while gap > 0:
    for i in range(gap, n):
        temp = my_l[i]
        j = i
        while j >= gap and my_l[j - gap] > temp:
            my_l[j] = my_l[j - gap]
            j -= gap
        my_l[j] = temp
    gap //= 2

end = time.time()

print("Best case: ", (end - start) * 1000)

#Середній випадок
my_l = [1, 45, 76, 0, -56, 7, -34, 23, 56, 12, 34, 67, 89, 90, -12, -45, -67, -89, -90, 99]
n = len(my_l)

start = time.time()

gap = n // 2
while gap > 0:
    for i in range(gap, n):
        temp = my_l[i]
        j = i
        while j >= gap and my_l[j - gap] > temp:
            my_l[j] = my_l[j - gap]
            j -= gap
        my_l[j] = temp
    gap //= 2

end = time.time()

print("Average case: ", (end - start) * 1000)

#Гірший випадок
my_l = list(range(20, 0, -1))
n = len(my_l)

start = time.time()

gap = n // 2
while gap > 0:
    for i in range(gap, n):
        temp = my_l[i]
        j = i
        while j >= gap and my_l[j - gap] > temp:
            my_l[j] = my_l[j - gap]
            j -= gap
        my_l[j] = temp
    gap //= 2

end = time.time()

print("Worst case: ", (end - start) * 1000)
