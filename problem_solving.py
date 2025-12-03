# return sum of an array with positive number
Sum of positive
Python:
def positive_sum(arr):
    sum = 0
    for n in arr:
        if n > 0:
            sum += n
    return sum
# -----------------------------------------------------------------------


# Convert number to reversed array of digits
def digitize(n):
    return list(map(int, str(n)[::-1]))

# ------------------------------------------------------------------------

# Will you make it?
def zero_fuel(distance_to_pump, mpg, fuel_left):
    return True if mpg * fuel_left >= distance_to_pump else False

# ------------------------------------------------------------------------

# Beginner - Reduce but Grow
def grow(arr):
    total = 1
    for n in arr:
        total = total * n
    return total
    
# ------------------------------------------------------------------------

# MakeUpperCase
def make_upper_case(s):
    return str.upper(s)

# ------------------------------------------------------------------------

# Beginner Series #1 School Paperwork
def paperwork(n, m):
    if n < 0 or m < 0:
        return 0
    else: return n * m
