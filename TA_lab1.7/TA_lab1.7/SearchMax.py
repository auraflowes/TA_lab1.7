import time

#Кращий випадок
my_l = list(range(100, 0, -1))
max_num = my_l[0]
count = 0

start = time.time()

for num in my_l:
    count += 1
    if num > max_num:
        max_num = num
        count += 1

end = time.time()

print(count, " Best case: ", (end - start) * 1000)

#Середній випадок
my_l = list(range(0, 100))

mid = int(len(my_l) / 2)
my_l[mid] = 99999

max_num = my_l[0]
count = 0

start = time.time()

for num in my_l:
    count += 1
    if num > max_num:
        max_num = num
        count += 1

end = time.time()

print(count, " Average case: ", (end - start) * 1000)

#Гірший випадок
my_l = list(range(0, 100))
max_num = my_l[0]
count = 0

start = time.time()

for num in my_l:
    count += 1
    if num > max_num:
        max_num = num
        count += 1

end = time.time()

print(count, " Worst case: ", (end - start) * 1000)
