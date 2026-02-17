# Take input from user
num = int(input("Enter a number: "))

# Store original number
original_num = num

# Find number of digits
num_digits = len(str(num))

# Initialize sum
sum = 0

# Calculate sum of digits raised to power
while num > 0:
    digit = num % 10
    sum += digit ** num_digits
    num = num // 10

# Check Armstrong
if sum == original_num:
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")
for num in range(1, 1001):
    order = len(str(num))
    sum = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        sum += digit ** order
        temp //= 10

    if sum == num:
        print(num)
