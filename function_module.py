# function to calculate factorial using a loop
def factorial(n):
    if n < 0:
        return "factorial is not defined for negative numbers"

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# calling the function with a sample number
number = 5
output = factorial(number)

# printing the result
print(f"factorial of {number} is {output}")