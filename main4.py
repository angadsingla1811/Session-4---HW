"""
Write a program to print the Fibonacci Series (First 10 terms)
What is Fibonacci Series?
A series in which each number is the sum of the previous two numbers.
Example:
0, 1, 1, 2, 3, 5, 8, 13, 21, 34
"""
prevtoprev = 0
prev = 1
for i in range(8):
    new = prevtoprev + prev
    print(new, end=" ")
    prevtoprev = prev
    prev = new
print(prevtoprev, prev, end=" ")
