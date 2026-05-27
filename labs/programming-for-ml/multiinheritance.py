#We can have multiple inheritance in Python e.g.:

class Hypercube:

    def __init__(self, n, l):
        self._dimension = n
        self._length = l

    def getDimension(self):
        return self._dimension

    def getLength(self):
        return self._length

    def setLength(self, l):
        if l < 0:
            l = 1
        self._length = l

    def whatAmI(self):
        print("I am a", self._dimension, "dimensional hypercube")


class hasArea:

    def area(self):
        """This should print the area"""
        pass

#Square inherits from both classes

class Square(Hypercube, hasArea):

    def __init__(self, l):
        Hypercube.__init__(self, 2, l)
        self._edges = 4

    def whatAmI(self):
        print("I am a square")

    def getEdges(self):
        return self._edges

    #What happens if I comment this method out? Then we call the inherited function that does nothing
    def area(self):
        return self._length * self._length

sq = Square(1.25)
sq.whatAmI()
print("I am", sq.getDimension(), "dimensional")
print("My edge length is", sq.getLength())
print("The number of my edges is", sq.getEdges())
print("My area is", sq.area()) #This calls the overriden function

#What happens if I call the method of the parent class?
h = hasArea()
print(h.area()) #It prints None
#What is this behavior similar to?
#hasArea is similar to an (informal) interface
#What is an interface? Why is it informal?
#h.area() is similar to an abstract class
#What is an abstract class?
