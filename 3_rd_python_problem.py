# Given a number, output the result based on the following rules: 

# If the number is divisible by 3, print "Fizz".

# If the number is divisible by 5, print "Buzz".

# If the number is divisible by both 3 and 5, print "FizzBuzz".

# Otherwise, print the number itself.

# For example:

# Test	Result
# fizz_buzz(18)
# Fizz
# fizz_buzz(25)
# Buzz
# fizz_buzz(30)
# FizzBuzz



def fizz_buzz(num):
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)


fizz_buzz(15)