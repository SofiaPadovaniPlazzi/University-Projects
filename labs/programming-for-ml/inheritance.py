#Create a parent class

class Hypercube:

    def __init__(self, n, l):
        #Add protected instance variables
        self._dimension = n
        self._length = l
        #What happens if we set the attributes to private?
        #self.__dimension = n
        #self.__length = l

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

#Create a child class

class Square(Hypercube):

    def __init__(self, l):
        #We initialize by calling the constructor of the parent
        #super().__init__(2, l) #This works too
        Hypercube.__init__(self, 2, l)
        #We can add new instance attributes
        self._edges = 4
        #Avoid this however. Why?
        #self._length = l
        #self._dimension = 2
        #print(super()._dimension) #Will result in error

    #We override the parent's method
    def whatAmI(self):
        print("I am a square")

    #We can add new methods
    def getEdges(self):
        return self._edges

    #What happens if the parent's attributes are private?
    def area(self):
        return self._length * self._length

#Create an instance of the parent
hc = Hypercube(5, 2)
hc.whatAmI()
print("My edge length is", hc.getLength())
#hc.area() #This fails, because area was defined in the child class

#Create an instance of the child
sq = Square(3)
sq.whatAmI() #This calls the overriden method
sq.setLength(2.5) #This is inherited
print("I am", sq.getDimension(), "dimensional") #Inherited
print("My edge length is", sq.getLength()) #Inherited
print("The number of my edges is", sq.getEdges()) #This is a new method in the child class
print("My area is", sq.area()) #This is new too

#We can have a hierarchy of classes e.g.:

class UnitSquare(Square):

    def __init__(self):
        Square.__init__(self, 1)

    def setLength(self, l):
        print("I am a unit square, you cannot set my length")

    def whatAmI(self):
        print("I am a unit square")

usq = UnitSquare()
usq.whatAmI()
print("My edge length is", usq.getLength())
print("The number of my edges is", usq.getEdges())
print("My area is", usq.area())
usq.setLength(4)

class Cube(Hypercube):

    def __init__(self, l):
        self._edges = 12
        self._faces = 6
        Hypercube.__init__(self, 3, l)

    def whatAmI(self):
        print("I am a cube")

    def getEdges(self):
        return self._edges

    def volume(self):
        return self._length * self._length * self._length

    def area(self):
        return 6 * self._length * self._length

c = Cube(1)
c.whatAmI()
c.setLength(1.1)
print("I am", c.getDimension(), "dimensional")
print("My edge length is", c.getLength())
print("The number of my edges is", c.getEdges())
print("My area is", c.area())
print("My volume is", c.volume())
