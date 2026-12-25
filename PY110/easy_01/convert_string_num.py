"""
Problem Statement:
-----------------
Write a function that takes a string of digits and returns the appropriate 
number as an integer. You may not use any of the standard conversion functions 
available in Python such as int. Your function should calculate
the result by using the characters in the string.

Examples:
--------
print(string_to_integer("4321") == 4321)  # True
print(string_to_integer("570") == 570)    # True

Data Structure:
--------------
- input: string
- output: int


Algorithm:
----------
- iterate through each character in the given string
- convert the rightmost ones by multiplying with 1
- declare a number variable and assign the first number to 
  it and then keep on adding the subsequent numbers.
- convert the second from the rightmost one by multiplying with 10
  then the next one by 100 and so on incrementing each number by 
  10 times.

"""

# My Solution
# def string_to_integer(string):
#     num = 0
#     string = string[::-1]
#     multiplier = 1
#     for idx in range(len(string)):
#         num += int(string[idx]) * multiplier
#         multiplier *= 10
#     return num

# print(string_to_integer("4321") == 4321)  # True
# print(string_to_integer("570") == 570)    # True


# Launch School Solution


def string_to_integer(s):
    DIGITS = {

        '0' : 0,
        '1' : 1,
        '2' : 2,
        '3' : 3,
        '4' : 4,
        '5' : 5,
        '6' : 6,
        '7' : 7,
        '8' : 8,
        '9' : 9,
    }

    value = 0
    for char in s:
        value = 10 * value + DIGITS[char]