# try:
#     num = int(input("Enter a number: "))
#     res = 100/num
#     print("Result is:", res)

# # except ValueError, ZeroDivisionError:
# #     print("Invalid input. Please enter a valid number.")        

# except ZeroDivisionError as e:
#     print("ZeroDivisionError occurred:", e)



## ----  2nd question ----

# balance = 1000.0

# try:
#     amount = float(input("Enter an amount: "))

#     if amount <= 0:
#         raise ValueError("Amount must be positive.")

#     if amount > balance:
#         raise ValueError("Insufficient balance.")

#     balance -= amount

# except ValueError as error:
#     print("Error:", error)

# else:
#     print("Withdrawal amount:", amount)
#     print("Remaining balance:", balance)

# finally:
#     print("Transaction completed.")



# ----- 3rd question ----

# str = input("Enter a string: ")
# try:
#     if not str.isalpha():
#         raise ValueError("Input must contain only alphabetic characters.")

#     print("You entered:", str)
# except ValueError as e:
#     print("Error:", e)


# ----- 4th question ----

