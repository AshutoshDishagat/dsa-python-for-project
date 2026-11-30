import math
import statistics
import threading
import time
from utils import formulas  # Q8: Import custom module from utils/


# Q1 & Q2: Circle class with tuple center and math calculations
class Circle:
    def __init__(self, name, radius, center=(0, 0)):
        # Q5: Exception handling for invalid radius
        if radius <= 0:
            raise ValueError(f"Invalid radius ({radius}). Radius must be greater than 0.")
        self.name = name
        self.radius = radius
        self.center = tuple(center)  # Stored as a tuple (x, y)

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


# Q9: Inheritance and method overriding
class Cylinder(Circle):
    def __init__(self, name, radius, height, center=(0, 0)):
        super().__init__(name, radius, center)
        if height <= 0:
            raise ValueError(f"Invalid height ({height}). Height must be greater than 0.")
        self.height = height

    # Overriding area() to return Total Surface Area: 2*pi*r*(r + h)
    def area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)

    # Volume: pi * r^2 * h
    def volume(self):
        return math.pi * (self.radius ** 2) * self.height

    def get_details(self):
        return (
            f"Cylinder: {self.name} | Center: {self.center} | Radius: {self.radius} | "
            f"Height: {self.height} | Total Surface Area: {self.area():.2f} | "
            f"Volume: {self.volume():.2f}"
        )


# Q3 & Q4: ShapeManager container class + statistics on radii list
class ShapeManager:
    def __init__(self):
        self.shapes = []  # List to store multiple Circle/Cylinder objects

    def add_shape(self, shape):
        self.shapes.append(shape)

    def display_all(self):
        print("\n--- All Shapes ---")
        for shape in self.shapes:
            shape.display()

    def get_statistics(self):
        radii = [s.radius for s in self.shapes]
        mean_val = statistics.mean(radii)
        median_val = statistics.median(radii)
        mode_val = formulas.calculate_mode(radii)
        return radii, mean_val, median_val, mode_val


# Q6 & Q10: Threaded function to generate and save report.txt
def generate_report(manager, filename="report.txt"):
    print("\n[Thread Started] Generating report...")
    time.sleep(2)

    radii, mean_val, median_val, mode_val = manager.get_statistics()

    with open(filename, "w") as file:
        file.write("=== Shape & Statistics Report ===\n\n")
        for shape in manager.shapes:
            file.write(shape.get_details() + "\n")

        file.write("\n--- Radius Statistics ---\n")
        file.write(f"Radii List : {radii}\n")
        file.write(f"Mean       : {mean_val:.2f}\n")
        file.write(f"Median     : {median_val:.2f}\n")
        file.write(f"Mode       : {mode_val}\n")

    print(f"[Thread Finished] Report saved to {filename}!")


# Q7: Read report.txt with FileNotFoundError handling
def read_report(filename="report.txt"):
    try:
        with open(filename, "r") as file:
            print(f"\n--- Reading {filename} ---")
            print(file.read())
    except FileNotFoundError:
        print(f"Error: '{filename}' does not exist.")


# --- Main Execution ---
if __name__ == "__main__":
    manager = ShapeManager()

    # Q5: Test valid and invalid shapes using try-except
    try:
        c1 = Circle("Small Circle", 5, (0, 0))
        c2 = Circle("Medium Circle", 7, (2, 3))
        c3 = Circle("Another Medium Circle", 7, (4, -1))
        cyl1 = Cylinder("Water Tank", 10, 15, (1, 1))

        manager.add_shape(c1)
        manager.add_shape(c2)
        manager.add_shape(c3)
        manager.add_shape(cyl1)

        # Triggers ValueError
        bad_circle = Circle("Broken Circle", -4, (0, 0))
        manager.add_shape(bad_circle)
    except ValueError as e:
        print("Validation Error:", e)

    # Q2 & Q3: Display all shapes
    manager.display_all()

    # Q10: Run report generation in a background thread
    t = threading.Thread(target=generate_report, args=(manager, "report.txt"))
    t.start()
    t.join()

    # Q7: Read the saved file and test FileNotFoundError
    read_report("report.txt")
    read_report("missing_file.txt")