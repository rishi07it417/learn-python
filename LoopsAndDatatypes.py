

# DATA TYPES
list1 = [1, 2, 3]
tuple1 = ('a', 'b', 'c')
set1 = {'india', 'us', 'uk'}
dictionary1 = {'rishi': 'java', 'karan': 'python', 'rohit': 'node'}
print(list1)
print(tuple1)
print(set1)
print(dictionary1)


keys = ['uk','france','india','north korea']
values = ['no nukes', 'no nukes', 'nukes', 'nukes']

nukesDict = dict(zip(keys, values))
print(nukesDict)

testString = tuple1.__getitem__(0) + ' ' + tuple1.__getitem__(1) + ' ' + tuple1.__getitem__(2)
print(testString)
print(len(testString))

testSubString = testString[0:3]
print(testSubString)

# LOOPS and Conditions
for i in range(0, len(keys)):
    print(keys[i])

    if i%2 == 0:
        print(i)
        print(keys[i], values[i])

counter = 0
while counter < 100:
    counter = counter + 1

    # pass for empty block, used when we want to do nothing for a condition
    if counter == 15:
        pass

    # elif for else if with break use when exiting loop
    elif counter == 90:
        print('breaking at', counter)
        break

    elif counter%3 == 0 and counter%5 == 0:
        print('skipped value', counter)
        continue
    else:
        print('value', counter)

else:
    print('while loop ended without break')