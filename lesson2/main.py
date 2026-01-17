# Объединение условий

# and
has_heart = True
has_eyes = True
has_nose = True
has_body = True
if has_heart == True and has_eyes == True and has_nose == True and has_body == True:
    print("This is a cat")
else:
    print("I dont know what is this")

# or
work = True
luck = True
if work == True or luck == True:
    print("You are billionaire!!!")
else:
    print("You are broke...")

# not
print(not True)

# while loop
i = 0
while i < 5:
    print('loop', i)
    i += 1



'''
    Задачи
    1. Пользователь вводит число. Проверить является ли оно двузначным
'''
number = int(input("Введите число "))

if number > 9  and number < 100 :
    print("Число двузначное")
else:
    print("Число не двузначное")

# print(number // 10)

'''
    2. Программа просит пользователя придумать и ввести сначала логин, затем пароль.
    Далее программа просит ввести свой логин и пароль.
    если введеные логин и пароль совпадают с придуманными,
    то программа выводит сообщение "Добро пожаловать!",
    если логин и пароль не совпадают, программа выводит сообщение "Доступ запрещен".
'''

# reg_login, reg_password = input("Придумайте логин"), input("Придумайте пароль")

# print("Регистрация успешна!")

# login, password = input("Введите логин"), input("Введите пароль")

# if reg_login == login and reg_password == password:
#     print("Добро пожаловать")
# else:
#     print("Доступ запрещен")

'''
    Вывести все нечетные числа от 8 до 33
'''

# i = 8
# while i <= 33:
#     if i % 2:
#         print(i)
#     i += 1

# i = 0.1
# while i <= 0.3:
#     print(i)
#     i += 0.1


'''
    Пользователь вводит числа пока не введет 0. Вывести сумму этих чисел
'''


number = int(input('Введите число '))
s = number

while number != 0:
    number = int(input('Введите число '))
    s += number

print(s)
