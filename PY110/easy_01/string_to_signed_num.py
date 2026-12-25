"""

Problem Statement:
-----------------
In the previous exercise, you developed a function that converts simple
strings to integers. In this exercise, you are going to extend that 
function to work with signed numbers. 

- A function that takes a strings of digits and returns the appropriate number
as integer. The string may have a leading + or - sign; If the first character
is a +, the function should return a positive number; if it
is -, the function should return a negative number. If there is no sign. return
a positive number.

- We may assume the string will always contain a valid number.

Example:
------
print(string_to_signed_integer("4321") == 4321)  # True
print(string_to_signed_integer("-570") == -570)  # True
print(string_to_signed_integer("+100") == 100)   # True

Data Structure:
---------------
- input : string
- output: an integer

Algorithm:
----------
- check the first character
- if it is '+' then return the integer from the 
  string at index 1 up to the last character with a + sign

- else if it is '-' then return the integer from the 
  string at index 1 up to the last character with a - sign  

- else return the integer from the 
  string at index 0 up to the last character with a + sign


"""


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
    
    return value

def string_to_signed_integer(digits):
    if digits[0] == '+':
        return +string_to_integer(digits[1:])
    elif digits[0] == '-':
        return -string_to_integer(digits[1:])
    else:
        return string_to_integer(digits)

print(string_to_signed_integer("4321") == 4321)  # True
print(string_to_signed_integer("-570") == -570)  # True
print(string_to_signed_integer("+100") == 100)   # True