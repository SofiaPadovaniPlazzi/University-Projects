#What happens if we simply do it this way?

#We define the class and add one attribute
class Square:
    length = 4

sq = Square() #Create an instance of the class
print(sq.length)
sq2 = Square() #And another one
#Then change variables through object and class
sq.length = 2
Square.length = 5

print(sq.length)
print(sq2.length)
#why is only one of them five?
#Because by setting sq.length we created a variable that hides the class length variable
#We can access the class variable too
#print(sq.__class__.length)

#A better way of doing it

class Square:
    #Static or class attribute
    sides = 4

    #Init function (constructor), parameterized
    def __init__(self, l):
        #Instance attribute
        self.length = l

    #Instance (normal) methods
    def area(self):
        return self.length * self.length
    #What is self?
    #We refer to instance specific content with self
    def perimeter(self):
        return 4 * self.length

sq = Square(2)
sq2 = Square(3)
print("The area of sq is", sq.area())
print("The perimeter of sq2 is", sq2.perimeter())

#If we change a field of an object, it does not affect the other one
sq.length = 4
print("The area of sq is", sq.area())
print("The perimeter of sq2 is", sq2.perimeter())

#Changing the class variable
Square.sides = 5
print(sq.sides)

#This does not work because we can't access an instance attribute through the class
#print(Square.length)

#What is wrong with the Square class?
#Let's try to bear in mind OOP concepts this time

class Cube:

    #The class attribute is private
    __sides = 6

    def __init__(self, l):
        #We can do some filtering
        if l < 0:
            l = 1
        #We add edge length as a private instance attribute
        self.__length = l

    #This would be a destructor, bu makes no sense to use it here
    #def __del__(self):

    #Get method for attribute
    def getLength(self):
        return self.__length

    #Set method for attribute
    def setLength(self, l):
        if l < 0:
            l = 1
        self.__length = l

    #How to return sides?
    #def getSides(self):
        #return self.__sides #Works, but best not to mix things up
        #return __sides #Does not work
        #return Cube.__sides #Works, but what is the point of having self here?

    #Defining a class method
    def getSides(cls):
        #return self._sides #Class method cannot access an instance (self)
        return cls.__sides
    #You would normally use class method for instantiation, so this has little practical value

    #Defining a static method
    #What attributes can we acces from the static method?
    #Useful for utility functions
    def isValid(length):
        if length < 0:
            print("Invalid edge length")
        else:
            print("Valid edge length")

c = Cube(4)
c2 = Cube(-1)

#We cannot access the length attribute directly
#print(c.length)
#print(c.__length)

#Only through the get/set functions
print("The edge length of c is", c.getLength())
print("The edge length of c2 is", c2.getLength())

#Neither can we access the class attribute
#print(Cube.__sides)
#print(c.__sides)

print("Object has", c.getSides(), "sides")

#We can call the static method from the class
Cube.isValid(-3)
#But not from the object
#c.isValid(-1)



