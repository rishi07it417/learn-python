import json

'''
myInput = input('Enter a string: ') 
print(myInput)
print(type(myInput))

myIntInput = int(input('Enter a number: '))
print(myIntInput)
print(type(myIntInput))
'''

myInputJsonToDict = json.loads(input('Enter a JSON string: '))
print(myInputJsonToDict)

# iterate JsonDict

for key in myInputJsonToDict:
    print('key:',key, '|||', 'value:',myInputJsonToDict[key])

