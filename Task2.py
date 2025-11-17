# Реализовать программу для бесконечной циклической последовательности чисел
# (например, 1-2-3-1-2-3-1-2…). Последовательность реализовать с помощью генераторной функции,
# количество чисел для вывода задаётся пользователем с клавиатуры.

def cyclic_sequence():
    while True:
        for num in [1, 2, 3]:
            yield num


num_a = input("Введите количество чисел для вывода: ")
num_a_one = num_a.split('.')

if num_a.isdigit():
    num_a = int(num_a)

    gen = cyclic_sequence()

    for i in range(num_a):
        print(next(gen))

elif num_a.count('.') == 1 and num_a_one[0].isdigit() and num_a_one[1].isdigit() or num_a.isalnum() or num_a.isalpha():
    print('Вы ввели не целое число')
