#!/usr/bin/env python3

import sys

x = input("Körpergrösse in cm:")
y = input("Körpergewicht in kg:")

body_height = float(x)
body_weight = float(y)

bmi = body_weight/(body_height*body_height)

print(f"Dein Body-Mass-Index: {bmi:0.2f}")
