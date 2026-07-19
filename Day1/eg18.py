#Class example in Python

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
    def is_adult(self):
        return self.age >= 18

person1 = Person("Alice", 12)
print(person1.greet())
print(person1.is_adult())