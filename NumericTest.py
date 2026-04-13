
# add Binary
a = 10

print('binary',bin(a))
print('hex',hex(a))
print('octal',oct(a))

# arithmetic operators
b = 10
c = 15

# add Binary
a = 10

print('binary', bin(a))
print('hex', hex(a))
print('octal', oct(a))

# arithmetic operators
b = 10
c = 15

print('#######Arithmetic#########33')  # Existing newline

# Addition
print(f"{b} + {c} = {b + c}")  # 10 + 15 = 25

# Subtraction
print(f"{b} - {c} = {b - c}")  # 10 - 15 = -5

# Multiplication
print(f"{b} * {c} = {b * c}")  # 10 * 15 = 150

# Division
print(f"{b} / {c} = {b / c}")  # 10 / 15 = 0.666...

# Floor Division
print(f"{b} // {c} = {b // c}")  # 10 // 15 = 0

# Modulus
print(f"{b} % {c} = {b % c}")  # 10 % 15 = 10

# Exponentiation
print(f"{b} ** {c} = {b ** c}")  # 10 ** 15 = 1000000000000000


# ... existing code ...

# Exponentiation
print(f"{b} ** {c} = {b ** c}")  # 10 ** 15 = 1000000000000000

# Relational operators
print("\n### Relational Operators ###")

# Equal to
print(f"{b} == {c}: {b == c}")  # 10 == 15: False

# Not equal to
print(f"{b} != {c}: {b != c}")  # 10 != 15: True

# Greater than
print(f"{b} > {c}: {b > c}")    # 10 > 15: False

# Less than
print(f"{b} < {c}: {b < c}")    # 10 < 15: True

# Greater than or equal to
print(f"{b} >= {c}: {b >= c}")  # 10 >= 15: False

# Less than or equal to
print(f"{b} <= {c}: {b <= c}")  # 10 <= 15: True


# ... existing code ...

# Less than or equal to
print(f"{b} <= {c}: {b <= c}")  # 10 <= 15: True

# Logical operators
print("\n### Logical Operators ###")

# Define some boolean variables for testing
x = b < c   # True (10 < 15)
y = b == c  # False (10 == 15)
z = b > c   # False (10 > 15)

# and
print(f"{x} and {y}: {x and y}")  # True and False: False

# or
print(f"{x} or {y}: {x or y}")    # True or False: True

# not
print(f"not {x}: {not x}")        # not True: False
print(f"not {y}: {not y}")        # not False: True

# Combined example
print(f"({x} and not {y}) or {z}: {(x and not y) or z}")  # (True and not False) or False: True


# ... existing code ...

# Combined example
print(f"({x} and not {y}) or {z}: {(x and not y) or z}")  # (True and not False) or False: True

# Unary operators
print("\n### Unary Operators ###")

# Unary plus
print(f"+{b} = {+b}")  # +10 = 10

# Unary minus
print(f"-{b} = {-b}")  # -10 = -10

# Bitwise NOT
print(f"~{b} = {~b}")  # ~10 = -11 (bitwise inversion)

# Logical NOT (unary)
print(f"not {b} = {not b}")  # not 10 = False (since 10 is truthy)
print(f"not 0 = {not 0}")    # not 0 = True (since 0 is falsy)
