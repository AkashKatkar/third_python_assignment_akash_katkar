# Task 1: Calculate Factorial Using a Function
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

num = int(input("Enter a number to calculate factorial1 (Using recursion technique): "))
fact_output = factorial(num)
print(fact_output)


def factorial(num):
    fact = 1
    for n in range(2, num+1):
        fact *= n
    return fact

num = int(input("Enter a number to calculate factorial (Using for loop): "))
fact_output = factorial(num)
print(fact_output)


print("\n")


# Task 2: Using the Math Module for Calculations
import math

num = float(input("Enter a number: "))

print(f"Square root: {math.sqrt(num)}")
print(f"Logarithm {math.log(num)}") # math.log(num, math.e) # Both are same - By default, uses natural log (base e)
print(f"Sine: {math.sin(num)}")
