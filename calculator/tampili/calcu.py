import os

num1 = float(os.environ["FIRST_NUMBER"])
num2 = float(os.environ["SECOND_NUMBER"])

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
