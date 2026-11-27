def salary(base_salart, bonus= 2000):

    total_salary = base_salart + bonus
    return total_salary

emp1 = salary(5000)

#positional argument
emp2 = salary(6000, 3000)

#keyword argument
emp3 = salary(bonus= 4000, base_salart= 7000)

print("Employee 1 salary:", emp1)
print("Employee 2 salary:", emp2)
print("Employee 3 salary:", emp3)