
# Test Iterator
a = [1,2,3,4,5,6,7,8,9]

itr = a.__iter__()

while True:
    try :
        print(next(itr))
    except StopIteration:
        break


print("=======================ITERATOR ENDs================")
print("+++++++++++++++++++++Genrator Begins ++++++++++++++")


class Gen:
    def __init__(self, n):
        self.n = n

    def square_generator(self):
        for i in range(self.n):
            yield i * i


# Calling it
gen = Gen(5)
genIter = iter(gen.square_generator())

while True:
    try:
        print(next(genIter))
    except StopIteration:
        break

print("--------------------------------END------------------------")


