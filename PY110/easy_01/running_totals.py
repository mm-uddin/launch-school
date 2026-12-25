"""
Problem Statement:
-----------------
Write a function that takes a list of numbers and returns a list with same
number of elements, but with each element's value being the running
total from the original list

Examples:
---------
print(running_total([2, 5, 13]) == [2, 7, 20])    # True
print(running_total([14, 11, 7, 15, 20])
      == [14, 25, 32, 47, 67])                    # True
print(running_total([3]) == [3])                  # True
print(running_total([]) == [])                    # True

Data Structure:
-------------
- input: list of numbers
- output: list of numbers

Algorithm:
- Iterate through given list of numbers
- Create a new list called running_total_list
- Create a new variable called running_total and assign to 0
- At every iteration of num_list update the running_total with
  adding the current value at current index of num_list
- Append the value of current running_total to running_total_list
- return the running_total_list

"""

def running_total(num_list):
    running_total_list = []
    running_total = 0
    
    for index in range(len(num_list)):
        running_total += num_list[index]
        running_total_list.append(running_total)


    return running_total_list

print(running_total([2, 5, 13]) == [2, 7, 20])    # True
print(running_total([14, 11, 7, 15, 20])
      == [14, 25, 32, 47, 67])                    # True
print(running_total([3]) == [3])                  # True
print(running_total([]) == [])                    # True