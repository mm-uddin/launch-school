"""
Problem:
-------
Given a string of words seperated by spaces, write a function that
swaps the first and last letter of every word.

We may assume every word contains at least one letter, and that the 
string will always contain at least one word. We may also assume that 
each string contains nothing but words and spaces, and that there are 
no leading, trailing, or repeated spaces.


Example:
-------
print(swap('Oh what a wonderful day it is')
      == "hO thaw a londerfuw yad ti si")  # True
print(swap('Abcde') == "ebcdA")            # True
print(swap('a') == "a")                    # True

Data Structures:
----------------
- input: string
- output: string

Algorithm:
- convert the given string to a list of words
- iterate though the list and swap the first and last characters of every word.

Implementation:
- declare a variable called list_of_words and assign 
 the list value of the split values of given string
- declare a variable called list_of_words_swapped
 - iterate through the words
 - convert each word to list of characters and assign the value to 
   a variable called list_of_characters.
 - make a copy of list_of_characters and assign it to 
   list_of_characters_copy variable. 

- swap the first and last characters of every word.
- Append the swapped word to the list_of_words_swapped list
- return a string after joining the words from list_of_words_swapped with
''.join() method.
   """


# My Implementation

# def swap(string):
#     list_of_words = string.split()
#     list_of_words_swapped = []
#     for word in list_of_words: 
#         list_of_characters = list(word)
#         list_of_characters_copy = list_of_characters.copy()
#         list_of_characters_copy[0] = list_of_characters[-1]
#         list_of_characters_copy[-1] = list_of_characters[0]
#         list_of_words_swapped.append(''.join(list_of_characters_copy))
#     return ' '.join(list_of_words_swapped)



# LS Implementation:

def swap(string):
    list_of_words = string.split()
    for index in range(len(list_of_words)):
        list_of_words[index] = swap_chars(list_of_words[index])
    return ' '.join(list_of_words)

def swap_chars(word):
    if len(word) == 1:
        return word
    else:
        return word[-1] + word[1:-1] + word[0]

print(swap('Oh what a wonderful day it is')
      == "hO thaw a londerfuw yad ti si")  # True
print(swap('Abcde') == "ebcdA")            # True
print(swap('a') == "a")                    # True