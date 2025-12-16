#Transportation on vacation
def rental_car_cost(d):
    base_cost = 40
    total = d * base_cost
    if d >= 7:
        total = total - 50
    elif d >= 3:
        total = total - 20
    return total
    
#How good are you really?
def better_than_average(class_points, your_points):
    return True if your_points > sum(class_points)/len(class_points) else False

#You Can't Code Under Pressure #1
def double_integer(i):
    return 2*i

#Find the smallest integer in the array
def find_smallest_int(arr):
    return min(arr)

#Sum Arrays
Python:
def sum_array(a):
    return sum(a) if a else 0

#Calculate average
def find_average(numbers):
    sum = 0
    if not numbers:
        return 0
    else:
        for n in numbers:
            sum += n
    return sum /len(numbers)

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
