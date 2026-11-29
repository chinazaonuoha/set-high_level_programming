#!/usr/bin/python3


"""
This module defines a class called LockedClass that
restricts the creation of new instance attributes.
The class uses the __slots__ attribute to
limit the instance attributes to only 'first_name'.
"""


class LockedClass:
    """A class that prevents the user from dynamically
    creating new instance attributes,
    except if the new instance attribute is called 'first_name'.
    """
    __slots__ = ['first_name']
