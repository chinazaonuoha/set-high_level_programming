#!/usr/bin/python3
"""
Write a function that returns a string "BestSchool"
and is called exactly the number of times
"""


def magic_string():
    """Returns a string 'BestSchool' and keeps track of
    the number of times it has been called."""
    magic_string.counter += 1
    return "BestSchool" + " BestSchool" * (magic_string.counter - 1)


magic_string.counter = 0
