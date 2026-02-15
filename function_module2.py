import math

# ask the user for a number
number = float(input("Enter a number: "))

# check if the number is positive for square root and logarithm
if number > 0:
  # perform calculation
  square_root = math.sqrt(number)
  natural_log = math.log(number)
  sine_value = math.sin(number)
  # display the results
  print("\nResults:")
  print("square root = ", square_root)
  print("natural logarithm(log base e):", natural_log)
  print("sine(in radians): ", sine_value)
elif number == 0:
    print("\nsquare root:",math.sqrt(number))
    print("natural logarithm is not defined for 0.")
    print("sine(in radians): ", math.sin(number))
else:
    print("\nSquare root and natural logarithm are not defined for negative numbers.")
    print("sine(in radians): ", math.sin(number))


