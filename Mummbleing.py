"""Mumbling
https://www.codewars.com/kata/5667e8f4e3f572a8f2000039
I define a function accum that takes a string and returns a new string where each character 
in the input string is repeated a number of times equal to its position in the string. 
The first presense of each character is capitalized, and subsequent occurances are in lowercase.
 Each group of characters is then separated by a hyphen.
"""
def accum(s):
    return "-".join(c.upper() + c.lower() * i for i, c in enumerate(s))