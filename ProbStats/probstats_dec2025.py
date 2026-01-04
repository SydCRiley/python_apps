#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module Name: probstats_dec2025.py
Author: Sydney Riley
Created: 2025-12-29
Description:
    Script to calculate number of combinations and permutations given hard coded variables n and r.

Usage:
    N/A as of 2025-12-29

Notes:
    - No references as of 2025-12-29
    - Variables are hard coded as of 2025-12-29. Add individual function call capabilities in future.
"""

__version__ = "1.0.0"
__author__ = "Sydney Riley"
__license__ = "GNU General Public License v3.0"

# -----------------------------
# Import statements start here
# -----------------------------
import sys
import numpy
import math


# Creating our own factorial function -- there is already a built in version, hehe
def factorial_recursive(n):
# Handle invalid input
    if n < 0:
        return "Factorial not defined for negative numbers"

    # Base case
    if n == 0 or n == 1:
        return 1

    # Recursive case
    return n * factorial_recursive(n - 1)

# Output: number of combinations given n elements and r choosen
# Description: used my recursive factorial function instead of built-in
def combo_mine(n, r):
    return factorial_recursive(n) / (factorial_recursive(n-r) * factorial_recursive(r))

# Output: number of combinations given n elements and r choosen
# Description: used built-in factorial function instead of my recursive version
def combo(n, r):
    return math.factorial(n) / (math.factorial(n-r) * math.factorial(r))


# Output: number of permutations given n elements and r choosen
# Description: used my recursive factorial function instead of built-in
def permute_mine(n, r):
    return factorial_recursive(n) / factorial_recursive(n-r)

# Output: number of permutations given n elements and r choosen
# Description: used built-in factorial function instead of my recursive version
def permute(n, r):
    return math.factorial(n) / math.factorial(n-r)

# Desc: Function to calculate the probability that there is a shared b-day in a group of n people
# Input: int number of people in a group
# Output: a decimal value - the probability that there's is a shared b-day in the group
# Note, Feb 29 is excluded for 365 days in a year every year.
def bday(n):
    days_in_year = 365
    return (1 - math.factorial(days_in_year)/(pow(days_in_year, n)*math.factorial(days_in_year-n)))



# get user input from the command line for n and r values
n_input = int(input("input n value: "))
r_input = int(input("input r value: "))


# output # of combinations and # of permutations based on user's input n and r values
print("Number of combinations: " + str(int(combo(n_input, r_input))));
print("Number of permutations: " + str(int(permute(n_input, r_input))));
print("Probability there's a shared b-day among the n people (" + str(n_input) + " people): " + str(bday(n_input)));

