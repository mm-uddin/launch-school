"""
Problem Statement:
------------------
Write a function that takes a string consisting of zero or more space-seperated
words and returns a dictionary that shows the number of words of different
sizes.

Examples:
--------
# All of these examples should print True

string = 'Four score and seven.'
print(word_sizes(string) == {4: 1, 5: 1, 3: 1, 6: 1})

string = 'Hey diddle diddle, the cat and the fiddle!'
print(word_sizes(string) == {3: 5, 6: 1, 7: 2})

string = 'Humpty Dumpty sat on a wall'
print(word_sizes(string) == {6: 2, 3: 1, 2: 1, 1: 1, 4: 1})

string = "What's up doc?"
print(word_sizes(string) == {6: 1, 2: 1, 4: 1})

print(word_sizes('') == {})

Data Structure:
---------------
- input: string
- output: dictionary with the length of the word and their count

Algoritm:
--------
- strip of white spaces from the given string.
- split the strings and get a list of words.
- Create an empty dictionary and add the word as key and their count as value.
- return the dictionary.

"""

def word_sizes(string):
    string = string.strip()
    string = string.split()
    word_count = {}

    for word in string:
        word_count[len(word)] = word_count.get(len(word), 0) + 1

    return word_count

string = 'Four score and seven.'
print(word_sizes(string) == {4: 1, 5: 1, 3: 1, 6: 1})

string = 'Hey diddle diddle, the cat and the fiddle!'
print(word_sizes(string) == {3: 5, 6: 1, 7: 2})

string = 'Humpty Dumpty sat on a wall'
print(word_sizes(string) == {6: 2, 3: 1, 2: 1, 1: 1, 4: 1})

string = "What's up doc?"
print(word_sizes(string) == {6: 1, 2: 1, 4: 1})

print(word_sizes('') == {})