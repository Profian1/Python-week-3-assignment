'''1 .Create a function named large_power() that takes two parameters named base and exponent.
If base raised to the exponent is greater than 5000, return True, otherwise return False'''

def large_power(base, exponent):
    """Check if base raised to exponent is greater than 5000."""
    if base ** exponent > 5000:
        return True
    else:
        return False

print(large_power(2, 12))  
# This will print False because 2^12 = 4096 which is not greater than 5000
print(large_power(2, 13))
# This will print True because 2^13 = 8192 which is greater than 5000


'''2.Create a function called divisible_by_ten() that has one parameter named num.
The function should return True if num is divisible by 10, and False otherwise.
Consider using modulo operator % to check for divisibility.'''

def divisible_by_ten(num):
    """Check if num is divisible by 10."""
    if num % 10 == 0:
        return True
    else:  
        return False

print(divisible_by_ten(20))  
# This will print True because 20 is divisible by 10
print(divisible_by_ten(23))  
# This will print False because 23 is not divisible by 10    

    