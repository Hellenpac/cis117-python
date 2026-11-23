class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Student:
    def __init__(self, name, score1=0, score2=0):
        self.name = name
        self.score1 = score1
        self.score2 = score2

    def calculate_average(self):
        return (self.score1 + self.score2) / 2

    def display_info(self):
        print(f"Student: {self.name}")
        print(f"Average: {self.calculate_average()}")

rectangle = Rectangle(3,4)
print(rectangle.width, rectangle.height)
print(rectangle.area())
anna = Student("Anna", 10, 9)
print(anna.calculate_average())
Student.calculate_average(anna)
anna.display_info()
print(anna)
john = Student("John")

