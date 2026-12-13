class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute

    def get_age(self):
        return self.__age

    # Reflection: Why is it better to access __age through get_age()?
    # Answer: It protects the age data from being accidentally changed or corrupted directly from outside the class.

person1 = Person("Lina", 20)
print(f"Name: {person1.name}")
print(f"Age: {person1.get_age()} (note this age is privately accessed)")
