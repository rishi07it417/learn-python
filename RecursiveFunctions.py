import sys

# Recursion limit before throw error
print ('recursion limit :-' , sys.getrecursionlimit())

# recursion function to get factorial of number
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)

fac = factorial(5)
print('factorial : ', fac)

# recursion function to print fibonacci series
def fibonacci(n):
    x,y = 0,1
    print(x,y, end=' ')
    count = 0
    while count < n:
        print(x+y,end=" ")
        x, y = y, x+y
        count += 1

fibonacci(10)


