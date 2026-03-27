# Program to check if 370 is an Armstrong number using a loop
number = 370
temp = number
sum_of_cubes = 0


while temp > 0:
    digit = temp % 10
    sum_of_cubes += digit ** 3
    temp //= 10

# Check if the sum of the cubes of its digits is equal to the number itself
if number == sum_of_cubes:
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")
