"""  Complementary DNA
https://www.codewars.com/kata/554e4a2f232cdd87d9000038
I defined a function and took the current character of the string and checked if it was A, T, C, or G.
then I added the complementary character to the result string and returned it at the end.
"""
def DNA_strand(dna):
    result =""
    for char in dna:
        if char == "A":
            result +="T"
        elif char =="T":
            result +="A"
        elif char == "C":
            result +="G"
        elif char == "G":
            result += "C"
    return result