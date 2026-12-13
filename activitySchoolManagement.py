from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    @abstractmethod
    def role(self):
        pass

# Note: Running `p = Person("Lina", 20)` will now give a TypeError because Person is abstract!
