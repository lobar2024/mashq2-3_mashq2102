#2
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def introduce(self):
#         print(f"Mening ismim: {self.name}")
#
#
# class Student(Person):
#     def __init__(self, name, age, faculty):
#         super().__init__(name, age)
#         self.faculty = faculty
#
#     def introduce(self):
#         super().introduce()
#         print(f"Men {self.faculty} fakultetida o'qiyman")
#
#
# s = Student('Ali', 20, 'Yuridistika')
# s.introduce()

#3
# class Vehicle:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.speed = speed
#
#     def move(self):
#         print('Harakatlanmoqda...')
#
# class Car(Vehicle):
#     def __init__(self, brand, speed, doors):
#         super().__init__(brand, speed)
#         self.doors = doors
#
#     def move(self):
#         super().move()
#         print(f'Avtomobil {self.speed} km/h  tezlikda ketmoqda')
#
# c = Car('Toyota', 30, 4)
# c.move()
