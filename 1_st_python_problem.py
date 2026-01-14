# Print the sum of numbers between a and b. Assume a < b. if a = 5, and b = 10 then it should print 45. (Explanation 5 + 6 + 7 + 8 + 9 + 10 = 45)

# For example:

# Test	Result

# print_sum_btw_ab(5, 10)
# 45


def print_sum_btw_ab(a, b):
    sum= 0
    while a <= b:
        sum = sum + a
        a = a + 1
    print(sum)

print_sum_btw_ab(5, 10)
    

