#       ASSIGNMENT NO O2

# Part A: LOOPS
# QUESTION NO 01
for i in range(1, 11, 1):
    print(i)

# QUESTION NO 02
for i in range(2, 21, 2):
    print(i)

# QUESTION NO 03
for ch in "Python":
    print(ch)

# QUESTION NO 04
for i in range(5, 0, -1):
    print(i)

# QUESTION NO 05
i = 1
while i <= 5:
    print(i)
    i += 1

# Part B: FUNCTION
# QUESTION NO 06
def greet():
    print("Hello Python")

greet()

# QUESTION NO 07
def print_number(num):
    print(num)

print_number(5)

# QUESTION NO 08
def add_numbers(a, b):
    print(a + b)

add_numbers(3, 4)

# QUESTION NO 09
def check_even_odd(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

check_even_odd(7)

# QUESTION NO 10
def print_numbers():
    for i in range(1, 6):
        print(i)

print_numbers()

# MINI PROJECT
def number_table(num):
    for i in range(1, 11):
        print(num, "x", i, "=", num * i)

number_table(3)