# Given a number n, print the even numbers from  n to 1. Eg if n = 13, 

# 12

# 10

# 8

# 6

# 4

# 2

# For example:

# Test	Result
# print_even_rev(13)
# 12
# 10
# 8
# 6
# 4
# 2
# print_even_rev(0)



def print_even_rev(n):
    for i in range(n, 0,-1):
        if i % 2 == 0:
            print(i)

print_even_rev(20)