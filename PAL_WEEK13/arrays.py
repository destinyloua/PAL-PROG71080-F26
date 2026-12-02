# PAL WEEK 13
# WEDNESDAY 
# NUMPY ARRAYS 

import numpy as np 

# An array is like a table with rows and columns 
arr_visual = np.array([
    ["R1C1", "R1C2", "R1C3"],
    ["R2C1", "R2C2", "R2C3"],
    ["R3C1", "R3C2", "R3C3"]
    ])

# Example of a numeric array
arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
    ])

if __name__ == "__main__":
    print(f"Visual Array:\n{arr_visual}")
    print(f"Numeric Array:\n{arr}") 

    # Use the numeric array (arr) to complete the following tasks:
    # TODO: Print the dimensions of the array.


    # TODO: Print the shape of the array.


    # TODO: Print the element in R2C1.


    # TODO: Create a new array that is the transpose of the original array and print it.
    # Remember: The tranpose means rows become columns and columns become rows.


    # TODO: Create a new array that squares the original array and print it.


    # TODO: Print the min, max, mean and sum of the original array.
    print(f"Min of the array: ")
    print(f"Max of the array: ")
    print(f"Mean of the array: ")
    print(f"Sum of the array: ")