def divide(a, b):
    return a / b

def smart_divide(func):
    def wrapper(a, b):
        if a < b:
            a, b = b, a
        return func(a, b)

    return wrapper

divide = smart_divide(divide)

ressult = divide(4,2)
print(ressult)

ressult = divide(2,4)
print(ressult)