# Паттерн «Фабричный метод»
# 1. Создайте абстрактный класс Animal, у которого есть абстрактный метод speak.
# 2. Создайте классы Dog и Cat, которые наследуют от Animal и реализуют метод speak.
# 3. Создайте класс AnimalFactory, который использует паттерн «Фабричный метод» для создания
# экземпляра Animal. Этот класс должен иметь метод create_animal, который принимает строку
# («dog» или «cat») и возвращает соответствующий объект (Dog или Cat).

from abc import ABC, abstractmethod


class Animal(ABC):

    @abstractmethod
    def speak(self):
        pass


class Dog(Animal):
    def speak(self):
        return "Гав-гав!"


class Cat(Animal):
    def speak(self):
        return "Мяу-мяу!"


class AnimalFactory:
    def create_animal(self, animal_type):
        if animal_type.lower() == "dog":
            return Dog()
        elif animal_type.lower() == "cat":
            return Cat()
        else:
            raise ValueError("Такого животного в этом зоопарке нет!")


factory = AnimalFactory()
animal1 = factory.create_animal("dog")
animal2 = factory.create_animal("cat")
# animal3 = factory.create_animal("cow") # проверка на другое животное

print(animal1.speak())
print(animal2.speak())
