import datetime
import bonus
import threading
import time

class Emp:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.__salary = 0
        self.joining_date = datetime.date.today()

    def display(self):
        print("Emp_id:", self.emp_id)
        print("Name:", self.name)
        print("Joining Date:", self.joining_date)
        print("Salary:", self.get_salary())
        print("Bonus:", self.calculate_bonus())
        
    def set_salary(self, salary):
        if salary < 0:
            raise ValueError("Salary should be greater than 0")
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def clauculate_bonus(self):
        return self.__salary * 0.1        

    def calculate_bonus(self):
        return bonus.bon(self.__salary)

class Company:
    
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display_employees(self):
        for employee in self.employees:
            employee.display()

def generate_report(employees):
        print("\nGenerating payroll report...")
        time.sleep(2)
        for emp in employees:
            emp.display()
            print("-" * 25)
        print("Payroll report complete!")    

          

class manager(Emp):
    def calculate_bonus(self):
        return self.get_salary() * 0.2

em1= Emp(1, "Ashutosh")
em2= Emp(2, "Rohit")

try:
    em1.set_salary(50000)
    em2.set_salary(60000)
except ValueError as e:
    raise ValueError("Salary should be greater than 0")
except Exception as e:
    print(e)


t = threading.Thread(target=generate_report, args=([em1, em2],))
t.start()
t.join()