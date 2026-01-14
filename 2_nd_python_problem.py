# Write a function that takes an integer as input and prints whether the number is Positive, Negative, or Zero

# For example:

# Test	Result

# print_number_sign(5)
# Positive
# print_number_sign(-3)
# Negative
# print_number_sign(0)
# Zero


def print_number_sign(num):
    if num > 0:
        print("Positive")
    elif num < 0:
        print("Negative")
    else:
        print("Zero")

print_number_sign(5)