class Car:
    def __init__(self, make, model, year, color):  # Corrected __init_ spelling
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.speed = 0

# Creating car objects outside the class
car1 = Car("Toyota", "Camry", 2022, "Red")
car2 = Car("Ford", "Mustang", 2023, "Black")

# Printing values
print(car1.make)   # Output: Toyota
print(car2.speed)  