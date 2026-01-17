# # 1
# print()
# print("Задание 1")
# print()

# number = int(input("Введите число "))

# if number >= 1 and number <= 100:
#     print("Диапазон от 1 до 100")
# elif number >= 200 and number <= 300:
#     print("Диапазон от 200 до 300")
# else:
#     print("Неизвестный диапазон")

# #___________________________________________

# # 2
# print()
# print("Задание 2")
# print()

# temp = 7
# time = 0

# while temp < 100:
#     temp += 1
#     time += 2

# print(time)

# #___________________________________________

# # 3
# print()
# print("Задание 3")
# print()

# i = 0
# while i < 5:
#     print(i + 1,"0" * 3)
#     i += 1

# #___________________________________________

# # 4
# print()
# print("Задание 4")
# print()

# height = int(input("Укажите высоту "))

# while height > 0:
#     print("*" * height)
#     height -= 1

# #___________________________________________

# # 5
# print()
# print("Задание 5")
# print()

# # Параметры коробки
# A = int(input("Длинна коробки "))
# B = int(input("Ширина коробки "))
# C = int(input("Высота коробки "))

# # Параметры двери
# M = int(input("Высота двери "))
# N = int(input("Ширина двери "))

# # Расчет
# if M >= A and (N >= B or N >= C):
#     print("Войдет")
# elif M >= B and (N >= A or N >= C):
#     print("Войдет")
# elif M >= C and (N >= A or N >= B):
#     print("Войдет")
# else:
#     print("Не войдет")

# #___________________________________________

# # 6
# print()
# print("Задание 6")
# print()

# h = int(input())
# i = 1

# while h > 0:
#     spaces = h - 1
#     print(" " * spaces + "*" * i)
#     i += 2
#     h -= 1


# #___________________________________________

# 7
# print()
# print("Задание 7")
# print()

# N = int(input("Введите конец последовательности "))
# number = 1

# while number ** 2 < N:
#     print(number ** 2)
#     number += 1

# #___________________________________________

# 9
# print()
# print("Задание 9")
# print()

# m = int(input("Сумма вклада ")) #1000
# k = int(input("Процентная ставка ")) #10
# s = int(input("Цель ")) #2000
# years = 0

# while m < s:

#     m += (m / 100 * k)
#     years += 1

# print(years)

# #___________________________________________

10
print()
print("Задание 10")
print()

n = 4444
last = n % 10
sum = 0

while n > 0:
    sum += last
    n //= 10
    last = n % 10

print(sum)
