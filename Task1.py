# Реализовать программу для вывода последовательности чисел Фибоначчи до определённого числа
# в последовательности. Номер числа, до которого нужно выводить, задаётся пользователем
# с клавиатуры. Для реализации последовательности использовать генераторную функцию.

def fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        yield a
        a, b = b, a + b


num_a = input("Введите номер числа в последовательности Фибоначчи: ")
num_a_one = num_a.split('.')

if num_a.isdigit():
    num_a = int(num_a)

    for num_a in fibonacci(num_a):
        print(num_a)

elif num_a.count('.') == 1 and num_a_one[0].isdigit() and num_a_one[1].isdigit() or num_a.isalnum() or num_a.isalpha():
    print('Вы ввели не целое число')
