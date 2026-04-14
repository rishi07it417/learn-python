from functools import reduce

nums = [1,2,3,4,5,6,7,8,9,10]
print(nums)

# filter lambda
odd = list(filter(lambda x: x % 2, nums))
print(odd)

# Map lambda
squared = list(map(lambda x: x**2, nums))
print(squared)

# reduce lambda
result =  reduce(lambda x,y: x+y, nums)
print(result)