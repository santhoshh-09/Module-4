# Module 4 - Question 1: Area of a Circle Using Class and Object

import math

class cse:
    def mech(self, r):
        area = math.pi * r ** 2
        print("Area of the circle:", round(area, 2))

radius = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(radius)
