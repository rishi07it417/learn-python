name = "Alice"
age = 30

# Without f-string
print("Hello, " + name + ". You are " + str(age) + " years old.")

# With f-string
print(f"Hello, {name}. You are {age} years old.")  # Output: Hello, Alice. You are 30 years old.

# With expressions
print(f"Next year, {name} will be {age + 1}.")  # Output: Next year, Alice will be 31.



a = 15
b = 15
print(a)

# Print memory address (identity) should be same for a and b
print(f"Memory address of a: {id(a)}, b: {id(b)}")

# Print hash value
print(f"Hash of a: {hash(a)}")
print(f"Hash of b: {hash(b)}")

# Print memory addres (identity) should be same for c
c = a
print(f"Memory address of c: {id(c)}")
print(f"Hash of c: {hash(c)}")

# Print memory addres (identity) should be different for c
d = a + b
print(f"Memory address of d: {id(d)}")
print(f"Hash of d: {hash(d)}")

