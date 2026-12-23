"""
Problem Statement:
-------------------

Write a program that solicits six (6) numbers from the user and prints a
message that describes whether the sixth number appears among the 
first five.
- input : six integers
- output: whether the sixth number is present in the inputs


Examples:
---------

Example 1:
Enter the 1st number: 25
Enter the 2nd number: 15
Enter the 3rd number: 20
Enter the 4th number: 17
Enter the 5th number: 23
Enter the last number: 17

17 is in 25,15,20,17,23.

Example 2:
Enter the 1st number: 25
Enter the 2nd number: 15
Enter the 3rd number: 20
Enter the 4th number: 17
Enter the 5th number: 23
Enter the last number: 18

18 isn't in 25,15,20,17,23.

Data Structure:
--------------
- input: integer
- output: an integer and check whether the sixth integer is present among
          the five integers
- We may want to use a list data structure to store the user inputs

Algorithm:
---------
- Store user inputs in a list untill the length of list is 5
- check the last number in the list matches with any number 
  in the list 

- Prompt user to insert the five numbers and store them in a list
- Prompt user to insert the last number
- Check whether the last number in the list of five numbers
- If the number is in the list then print the number is in the list
  of numbers
- If the number is not in the list then print the number is not in the 
  list of numbers

"""

def search_num():
    index = 1
    user_number_list = []
    while index < 6:
        user_number = input(f'Enter the number {index}: ')
        user_number_list.append(user_number)
        index += 1
    user_target_number = input(f'Enter the last number: ')
    if user_target_number in user_number_list:
        print(f'{user_target_number} is in {",".join(user_number_list)}')
    else:
        print(f"{user_target_number} isn't in {','.join(user_number_list)}")

search_num()