class Person:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"My name is {self.name}"


class Employee(Person):

    def introduce(self):
        return f"I am employee {self.name}"