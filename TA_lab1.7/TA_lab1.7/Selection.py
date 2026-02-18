#Сортування вибором
import time

#Кращий випадок
my_l = list(range(0,20))
n = len(my_l)

start = time.time()

for i in range(n):
    min_idx = i
    for j in range(i+1, n):
        if my_l[j] < my_l[min_idx]:
            min_idx = j
    my_l[i], my_l[min_idx] = my_l[min_idx], my_l[i]

end = time.time()

print("Best case: ", (end - start) * 1000)

#Середній випадок

my_l = [1, 45, 76, 0, -56, 7, -34, 23, 56, 12, 34, 67, 89, 90, -12, -45, -67, -89, -90, 99]
n = len(my_l)

start = time.time()

for i in range(n):
    min_idx = i
    for j in range(i+1, n):
        if my_l[j] < my_l[min_idx]:
            min_idx = j
    my_l[i], my_l[min_idx] = my_l[min_idx], my_l[i]

end = time.time()

print("Average case: ", (end - start) * 1000)

#Гірший випадок

my_l = list(range(20, 0, -1))
n = len(my_l)

start = time.time()

for i in range(n):
    min_idx = i
    for j in range(i+1, n):
        if my_l[j] < my_l[min_idx]:
            min_idx = j
    my_l[i], my_l[min_idx] = my_l[min_idx], my_l[i]

end = time.time()

print("Worst case: ", (end - start) * 1000)

    
