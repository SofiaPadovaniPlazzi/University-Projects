# PY 14-1, 15-2, 17-2, 18-1.

# 14-1

"""
Exercise 14.1. Write a function called sed that takes as arguments a pattern string, a replacement string, and two filenames;
it should read the first file and write the contents into the second file (creating it if necessary). If the pattern
string appears anywhere in the file, it should be replaced with the replacement string.

If an error occurs while opening, reading, writing or closing files, your program should catch the exception,
print an error message, and exit.
"""


def sed(pattern, replacement, f1, f2):
    try:
        f1 = open(f1, "r")
    except:
        print("Something went wrong")
        return

    try:
        f2 = open(f2, "w")
    except:
        print("Something went wrong")
        return

    for line in f1:
        line = line.replace(pattern, replacement)
        f2.write(line)

    f1.close()
    f2.close()


sed("world", "buddy", "f1.txt", "f2.txt")

#15-2

"""
Write a function called draw_rect that takes a Turtle object and a Rectangle and uses the Turtle to draw the Rectangle. 
See Chapter 4 for examples using Turtle objects.
Write a function called draw_circle that takes a Turtle and a Circle and draws the Circle."""


import turtle

bob = turtle.Turtle() #define turtle object
print(bob)

def draw_rect(bob, rectangle):
    for i in range(2):
        bob.fd(rectangle.width)
        bob.lt(90)
        bob.fd(rectangle.height)
        bob.lt(90)

def draw_circle(bob, circle):
    bob.circle(circle.radius)


class Rectangle:
    """Represents a rectangle.
    attributes: width, height.
    """
    def __init__(self, width, height):
        self.width = width
        self.height = height

class Circle:
    """Represents a circle.
    attributes: radius.
    """
    def __init__(self, radius):
        self.radius = radius


#object of the classes Rectangle and Circle
rectangle = Rectangle(100.0,200.0)
circle = Circle(50)

draw_rect(bob, rectangle)
draw_circle(bob, circle)

turtle.mainloop()