"""
Assignment 4 Problem 1: Count how many times a substring appears in a string using both iterative and recursive approaches
August 3rd, 2025
Vishnu Chandrashekar
"""

from string import *

def countSubstrMatches(srch_str, sub_str):
    """
    Iteratively count how many times a substring occurs inside a given string.

    Args:
        srch_str (str): The text to search within.
        sub_str (str): The substring to find.

    Returns:
        int: The number of times sub_str is found inside srch_str.
    """
    count = 0
    index = 0

    while True:
        pos = srch_str.find(sub_str, index)
        if pos == -1:
            break
        count += 1
        index = pos + 1
    return count


def countSubstrRecursive(srch_str, sub_str, start=0):
    """
    Recursively count how many times a substring occurs inside a given string.

    Args:
        srch_str (str): The text to search within.
        sub_str (str): The substring to find.
        start (int): Index to begin searching from (default is 0).

    Returns:
        int: The number of times sub_str is found inside srch_str.
    """
    pos = srch_str.find(sub_str, start)
    if pos == -1:
        return 0
    return 1 + countSubstrRecursive(srch_str, sub_str, pos + 1)


# ----------------------------------
# Testing Section
# ----------------------------------

# print(countSubstrMatches("atatattta", "ata"))             # Expected: 2
# print(countSubstrMatches("hello world hello", "hello"))   # Expected: 2
# print(countSubstrRecursive("atatattta", "ata"))           # Expected: 2
# print(countSubstrRecursive("pythonpython", "python"))     # Expected: 2