#Сортування вставками
import time

#Кращий випадок
my_l = list(range(0,20))

start = time.time()

for i in range(1, len(my_l)):
    key = my_l[i]
    j = i - 1
    while j >= 0 and key < my_l[j]:
        my_l[j + 1] = my_l[j]
        j -= 1
    my_l[j + 1] = key

end = time.time()

print("Best case: ", (end - start) * 1000)

#Середній випадок
my_l = [1, 45, 76, 0, -56, 7, -34, 23, 56, 12, 34, 67, 89, 90, -12, -45, -67, -89, -90, 99]

start = time.time()

for i in range(1, len(my_l)):
    key = my_l[i]
    j = i - 1
    while j >= 0 and key < my_l[j]:
        my_l[j + 1] = my_l[j]
        j -= 1
    my_l[j + 1] = key

end = time.time()

print("Average case: ", (end - start) * 1000)

#Гірший випадок
my_l = list(range(20, 0, -1))

start = time.time()

for i in range(1, len(my_l)):
    key = my_l[i]
    j = i - 1
    while j >= 0 and key < my_l[j]:
        my_l[j + 1] = my_l[j]
        j -= 1
    my_l[j + 1] = key

end = time.time()

print("Worst case: ", (end - start) * 1000)

