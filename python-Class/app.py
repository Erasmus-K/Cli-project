# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def speak(self):
#         print(f"My name is {self.name}.")

# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name) # Calls the parent class's __init__
#         self.breed = breed

#     def speak(self):
#         super().speak() # Calls the parent's speak method
#         print(f"I am a {self.breed}.")

# my_dog = Dog("Buddy", "Labrador")
# my_dog.speak()


class Person:
    def __init__(self, name, age=23):
        self.name = name
        self.age = age

# Create an instance and use it
p1 = Person("Erasmus", 23)
print(f"Hello am {p1.name}")

# Practice example - Simple Car class
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.is_running = False
    
    def start(self):
        self.is_running = True
        print(f"{self.brand} {self.model} is now running!")
    
    def stop(self):
        self.is_running = False
        print(f"{self.brand} {self.model} has stopped.")

# Try this example:
my_car = Car("Toyota", "Camry")
my_car.start()
my_car.stop()
        
        
    