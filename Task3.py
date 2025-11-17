# Паттерн «Строитель»
# 1. Создайте класс Pizza, который содержит следующие атрибуты: size, cheese, pepperoni, mushrooms, onions, bacon.
# 2. Создайте класс PizzaBuilder, который использует паттерн «Строитель» для создания
# экземпляра Pizza. Этот класс должен содержать методы для добавления каждого из атрибутов Pizza.
# 3. Создайте класс PizzaDirector, который принимает экземпляр PizzaBuilder
# и содержит метод make_pizza, который использует PizzaBuilder для создания Pizza.


class Pizza:
    def __init__(self, size=None, cheese=False, pepperoni=False, mushrooms=False, onions=False, bacon=False):
        self.size = size
        self.cheese = cheese
        self.pepperoni = pepperoni
        self.mushrooms = mushrooms
        self.onions = onions
        self.bacon = bacon

    def __str__(self):
        ingredients = []
        if self.cheese:
            ingredients.append("Cheese")
        if self.pepperoni:
            ingredients.append("Pepperoni")
        if self.mushrooms:
            ingredients.append("Mushrooms")
        if self.onions:
            ingredients.append("Onions")
        if self.bacon:
            ingredients.append("Bacon")
        return f"Pizza(size = {self.size}, ingredients = {' , '.join(ingredients)})"


class PizzaBuilder:
    def __init__(self):
        self.reset()

    def reset(self):
        self._pizza = Pizza()

    def set_size(self, size):
        self._pizza.size = size
        return self

    def add_cheese(self):
        self._pizza.cheese = True
        return self

    def add_pepperoni(self):
        self._pizza.pepperoni = True
        return self

    def add_mushrooms(self):
        self._pizza.mushrooms = True
        return self

    def add_onions(self):
        self._pizza.onions = True
        return self

    def add_bacon(self):
        self._pizza.bacon = True
        return self

    def get_result(self):
        pizza = self._pizza
        self.reset()
        return pizza


class PizzaDirector:
    def __init__(self, builder):
        self.builder = builder

    def make_pizza(self):
        return self.builder.get_result()


builder = PizzaBuilder()
director = PizzaDirector(builder)

custom_pizza = builder.set_size('Medium').add_cheese().add_mushrooms().add_onions().get_result()
print(custom_pizza)
