"""Disemvowel Trolls
https://www.codewars.com/kata/52fba66badcd10859f00097e
In my code I define vowels as "aeiouAEIOU" and use this definition to remove vowels from a given string. 
By checking each character against this set of vowels, I am able to remove all vowels from the given string.
"""
def disemvowel(string_):
    vowels = "aeiouAEIOU"
    result = ""
    for char in string_:
        if char not in vowels:
            result += char
    return result