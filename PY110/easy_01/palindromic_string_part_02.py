"""
Palindrome Problem -02

Problem Statement:
------------------
Write a function that return s True if the string passed as argument is 
a palindrome, False otherwise. A palindrome reads the same forwards and 
backwards.

This time, however, the function should be case-insensitive, and should ignore
all non-alphanumeric characters. 

We can also use the function is_palindrome(string) that we defined earlier. 

Examples:
--------
print(is_real_palindrome('madam') == True)           # True
print(is_real_palindrome('356653') == True)          # True
print(is_real_palindrome('356635') == False)         # True
print(is_real_palindrome('356a653') == True)         # True
print(is_real_palindrome('123ab321') == False)       # True

# case doesn't matter
print(is_real_palindrome('Madam') == True)           # True

# only alphanumerics matter
print(is_real_palindrome("Madam, I'm Adam") == True) # True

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

def is_real_palindrome(string):
    cleaned_string = ''
    for char in string:
        if char.isalnum():
            cleaned_string += char.casefold()
    
    return is_palindrome(cleaned_string)
 

print(is_real_palindrome('madam') == True)           # True
print(is_real_palindrome('356653') == True)          # True
print(is_real_palindrome('356635') == False)         # True
print(is_real_palindrome('356a653') == True)         # True
print(is_real_palindrome('123ab321') == False)       # True

# case doesn't matter
print(is_real_palindrome('Madam') == True)           # True

# only alphanumerics matter
print(is_real_palindrome("Madam, I'm Adam") == True) # True