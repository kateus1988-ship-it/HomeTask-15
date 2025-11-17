# Паттерн «Стратегия»
# 1. Создайте класс Calculator, который использует разные стратегии для выполнения математических операций.
# 2. Создайте несколько классов, каждый реализует определенную стратегию математической операции, например, Addition, Subtraction, Multiplication, Division. Каждый класс должен содержать метод execute, который принимает два числа и выполняет соответствующую операцию.
# 3. Calculator должен иметь метод set_strategy, который устанавливает текущую стратегию, и метод calculate, который выполняет операцию с помощью текущей стратегии.


from abc import ABC, abstractmethod


class Strategy(ABC):

    @abstractmethod
    def execute(self, a, b):
        pass


class Addition(Strategy):
    def execute(self, a, b):
        return a + b


class Subtraction(Strategy):
    def execute(self, a, b):
        return a - b


class Multiplication(Strategy):
    def execute(self, a, b):
        return a * b


class Division(Strategy):
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Ошибка. Делить на ноль, нельзя")
        return a / b


class Calculator:
    def init(self):
        self.strategy = None

    def set_strategy(self, strategy):
        self.strategy = strategy

    def calculate(self, a, b):
        if not self.strategy:
            raise ValueError("Стратегия не установлена. Данной математической операции в данном калькуляторе нет")
        return self.strategy.execute(a, b)


calculator = Calculator()

calculator.set_strategy(Addition())
print("Сложение чисел:", calculator.calculate(10, 5))

calculator.set_strategy(Subtraction())
print("Вычитание чисел:", calculator.calculate(10, 5))

calculator.set_strategy(Multiplication())
print("Умножение чисел:", calculator.calculate(10, 5))

calculator.set_strategy(Division())
print("Деление чисел:", calculator.calculate(10, 5))
