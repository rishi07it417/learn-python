
#Right angle triangle
for i in range(5):
    print('*' * (i + 1))


#Right angle invert

for i in range(5):
    print('*' * (5-(i + 1)))



# traditional style
for i in range(5):
    for j in range(5):
        print('*', end='')  # Print '*' without a newline
    print()  # Print a newline after each row
