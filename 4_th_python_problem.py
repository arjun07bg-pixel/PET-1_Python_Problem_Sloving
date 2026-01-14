# You are the newly hired programmer for Ola. You need to write

# software to calculate the total cost of a ride. Here is the split-up of cost

# For premium ride it's 30 INR per KM,

# For a Luxury ride, it's 20 INR per KM,

# For an Ordinary ride, it’s 15 INR per KM

# You need to the calculate the total cost for given number of kms ‘k’ and type of ride ‘t’

# Tax is fixed as 10% on the total amount

# Type of ride ‘t’ will be given by the user.

# t = ‘P’ is premium ride,

# t = ‘L’ is luxury ride,

# t = ‘O’ is Ordinary ride.

# t = Anyother input print “Invalid Input”

 

# If kms is given as negative print “Invalid Input”

# Please use  print(int(total_cost)) to avoid testcases failing due to decimal points.  You can assume all values are integers.

# For example:

# Test	Result
# calculate_ride_cost('P', 10)
# 330
# calculate_ride_cost('L', -10)
# Invalid Input
# calculate_ride_cost('X', 6)
# Invalid Input



def calculate_ride_cost(ride_type, kms):
    if kms <= 0:
        print("Invalid Input")
    
    elif ride_type == 'P':
        total = kms * 30
        tax = total * 0.10
        print(int(total + tax))
        
    elif ride_type == 'L':
        total = kms * 20
        tax = total * 0.10
        print(int(total + tax))
        
    elif ride_type == 'O':
        total = kms * 15
        tax = total * 0.10
        print(int(total + tax))
        
    else:
        print("Invalid Input")


calculate_ride_cost('P', 20)
