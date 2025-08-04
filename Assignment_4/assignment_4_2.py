"""
Assignment 4 Problem 2: Collect all start positions of a substring inside a string
August 3rd, 2025
Vishnu Chandrashekar
"""

from string import *

def allMatchesIndices(srch_str, sub_str):
    """
    Find all starting positions of a substring inside a string.

    Args:
        srch_str (str): The text to search.
        sub_str (str): The substring pattern to locate.

    Returns:
        tuple: A tuple of indices where sub_str occurs in srch_str.
               Returns an empty tuple if no matches are found.
    """
    matches = []
    index = 0

    while True:
        pos = srch_str.find(sub_str, index)
        if pos == -1:
            break
        matches.append(pos)
        index = pos + 1  # continue search from the next position
    return tuple(matches)


# ----------------------------------
# Testing Section
# ----------------------------------

# print(allMatchesIndices("atatattta", "ata"))       # Expected: (0, 2)
# print(allMatchesIndices("atatatatta", "ata"))      # Expected: (0, 2, 4)
# print(allMatchesIndices("atattatta", "Python"))    # Expected: ()
# print(allMatchesIndices("banana", "na"))           # Expected: (2, 4)