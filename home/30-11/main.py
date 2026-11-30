import math
import statistics
import threading
import time
import formulas


class Circle:
    def __init__(self,name,radius,center=(0,0)):

        if radius <= 0:
            raise ValueError("Radius should be greater than 0")
        self.name = name
        self.radius = radius
        self.center = tuple(center)

        def area(self):
            return formulas.circle_area(self.radius)

        def circumference(self):
            return formulas.circle_circumference(self.radius)
        def get_details(self):
            return (
                f"Circle: {self.name} | Center: {self.center} | Radius: {self.radius} | "
                f"Area: {self.area():.2f} | Circumference: {self.circumference():.2f}"
                    )

        def display(self):
            print(self.get_details())


#Q3. Create a ShapeManager class that stores multiple Circle objects in a list and displays all of them (5)

# Q4. Store all radii in a list and calculate the Mean, Median, and Mode using the statistics module (5)
class shapemanager:

    def __init__(self):
        self.list = []

    def add_shape(self, shape):
        self.list.append(shape)
                      


        