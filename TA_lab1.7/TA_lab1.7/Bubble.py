#Сортування бульбашкою
import time

#Кращий випадок
my_l = list(range(0,20))
n = len(my_l)

start = time.time()

for i in range(n - 1):
    swapped = False
    for j in range(0, n - i - 1):
        if my_l[j] > my_l[j + 1]:
            my_l[j], my_l[j + 1] = my_l[j + 1], my_l[j]
            swapped = True
        if not swapped:
            break

end = time.time()

print("Best case: ", (end - start) * 1000)

#Середній випадок
my_l = [1, 45, 76, 0, -56, 7, -34, 23, 56, 12, 34, 67, 89, 90, -12, -45, -67, -89, -90, 99]
n = len(my_l)

start = time.time()

for i in range(n - 1):
    for j in range(0, n - i - 1):
        if my_l[j] > my_l[j + 1]:
            my_l[j], my_l[j + 1] = my_l[j + 1], my_l[j]
            swapped = True

end = time.time()

print("Average case: ", (end - start) * 1000)

#Гірший випадок
my_l = list(range(20, 0, -1))
n = len(my_l)

start = time.time()

for i in range(n - 1):
    for j in range(0, n - i - 1):
        if my_l[j] > my_l[j + 1]:
            my_l[j], my_l[j + 1] = my_l[j + 1], my_l[j]

end = time.time()

print("Worst case: ", (end - start) * 1000)
