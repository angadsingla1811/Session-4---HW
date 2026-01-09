"""
Write a program to print the factorial of a given number

What is a Factorial?
Factorial of a number means:
n! = 1 × 2 × 3 × ... × n
Example:
1! = 1
2! = 2
3! = 6
4! = 24
5! = 120
"""
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact *= i
print(num,"!",fact)
