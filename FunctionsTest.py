
# Global Variables
a = 10
b = 20

# function with default value
def infor(name,age=18):
    print(name,age)

infor("Alice")  # Output: Alice 18
infor("Bob", 25)  # Output: Bob 25
infor(age=38,name="Alice")  # Output: Alice 38

# function with multiple returns
def add(a,b):
    a = 2
    return a+b,b-a

result = add(a,b)
print(result)
res1,res2 = add(a,b)
print(res1)
print(res2)


# function updating global variables
def sum(a,b):
    globals()['a'] = globals()['a'] + 1
    globals()['b'] = globals()['b'] + 1

    return globals()['a']+globals()['b']

result = sum(a,b)
print(result)

# function with multiple inputs
def avg(*args):
    l = len(args)
    x = 0;
    for z in args:
        x += z
    x = x/l

    return x

result = avg(1,2,3,4,5)
print(int(result))

## function with multiple name and values
def dictn(**args):
    print(args)
    return args

result = dictn(name="Alice",age=30,city="New York")
print(result)


