"""
Problem Statement:
------------------
Writr a function that return s True if the string passed as argument is 
a palindrome, False otherwise. A palindrome reads the same forwards and 
backwards. For this problem, the case matters and all characters matter.

Examples:
--------
rint(is_palindrome('madam') == True)
print(is_palindrome('356653') == True)
print(is_palindrome('356635') == False)

# case matters
print(is_palindrome('Madam') == False)

# all characters matter
print(is_palindrome("madam i'm adam") == False)

Data Structure:
---------------
- input: String
- output: bollean value either True or False

Algorithm:
----------
- Check whether the given string and reverse of that string 
  is equal.
- returns True if they are equal.
- return False if they are not equal

"""

def is_palindrome(string):
    return string == string[::-1]

print(is_palindrome('madam') == True)
print(is_palindrome('356653') == True)
print(is_palindrome('356635') == False)

# case matters
print(is_palindrome('Madam') == False)

# all characters matter
print(is_palindrome("madam i'm adam") == False)