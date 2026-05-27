s="Halka"
n=3
x=[[1,2],[3,4,5,6]]
if len(x)>len(s) or x[0][1]==n-1:
     print("Frost")
elif len(s)>n:
     print("Sommar!")
else:
     print("Vinter!")


print(str(x[0][1]))

"""Which printout does the following program result in:"""
s="a"
for i in [0,1,2]:
     s = s + chr( ord(s[i])+1 ) #ord is the ASCII value of a
print(s)

v=float("3.0"+"4"+str( int("1"+"2")+1 ))
print(v)



def insert(lst, e):
     i=0
     while lst[i]<e:
          i = i+1
     lst[i:i] = [e]

def splitIfFull(lst):
     if len(lst)>4:
          return (lst[:3],lst[3:])
     else:
          return (lst,[])

lst1 = [1,3,5]
insert(lst1,4)
(lst2,lst3) = splitIfFull(lst1)
lst3[:] = lst1[:]

print(lst1, lst2, lst3)


def findMul(s, c):
    result = ''
    count = 0
    for char in s:
        if char == c:
            count += 1
            result += c * count
        else:
            result += char
    return result

# Example usage:
print(findMul("abababab", "b"))  # Output: 'ababbabbbabbbb'
print(findMul("abababab", "x"))  # Output: 'abababab'

findMul("ababab","b")

def increaseCounter(filename):
     try:
          with open(filename,'r') as f:
               v = int(f.readline())
               f.close()
          with open(filename,'w') as f:
               f.write(str(v+1)+'\n')
               f.close()
     except(FileNotFoundError, ValueError):
          raise ValueError("File missing")



def fileCounter():
     bool_var = True
     while bool_var:
          filename = input("Press enter to count.")
          try:
               increaseCounter(filename)
          except:
               bool_var = False


def palindrome(string_var):
     lst = []  # Avoid using the name "list" for your variables as it's a built-in type.
     for char in string_var:
        lst.append(char)
     for j in range(len(lst) // 2):  # Use integer division (//) for the loop range.
          if lst[j] != lst[-j - 1]:  # Check if characters at corresponding positions are not equal.
               return False

     return True


print(palindrome("radar"))

out_list = []
def multiples(list):
     for num in range(len(list)):
          if list[num] in out_list:
               continue
          else:
               out_list.append(list[num])
     print(out_list)

multiples("banana")

def remove_space(string):
     out = ""

     for i in string:
          if i == " ":
               continue
          else:
               out += i
     print(out)

remove_space("ciao bella")


class Starfighter:
     def __init__(self, name, pilot, location, maximum_hull_points):
          self.name = name
          self.pilot = pilot
          self.location = location
          self.maximum_hull_points = maximum_hull_points
          self.hull_points = maximum_hull_points

     def goto(self, string):
          self.location = string
          print(self.location)

     def takeDemage(self, number):
          self.hull_points = self.hull_points - number
          if self.hull_points <= 0:
               print(self.name + " ejected safely")

sf = Starfighter("Jon","pilots","Lisbona",3)
sf.takeDemage(1)
sf.goto("bolo")
import random
class Xwing(Starfighter):

     def __init__(self, name, pilot, location):
          super().__init__(name, pilot, location, 50)
          self.maximum_lasers = 4
          self.maximum_torpedoes = 6
          self.maximum_shield_units = 50
          self.current_shield = self.maximum_shield_units
          self.current_torpedoes = self.maximum_torpedoes

     def takeDemage(self, demage):
          if self.current_shield <= 0:
               self.hull_points = self.hull_points - demage
          else:
               if self.current_shield >= demage:
                    self.current_shield = self.current_shield - demage
               else:
                    self.current_shield = self.current_shield - demage
                    self.hull_points = self.hull_points + self.current_shield
                    self.current_shield = 0
          if self.hull_points < 0:
               print(self.name + " ejected safely")

     def attack(self, starfighter_obj):
          print(f"{self.name} fires on {starfighter_obj.name}")
          demage = self.maximum_lasers * 20
          starfighter_obj.takeDemage(demage)
          if starfighter_obj.hull_points <= 0:
               print(f"{self.name} destroyed {starfighter_obj.name}")

     def trenchRun(self):
          self.current_torpedoes = self.current_torpedoes - 2
          print(self.pilot)
          i = random.randint(1,100)
          if  i < 33:
               print("successfully destroys the Death Star! (Everyone escaped safey")
          else:
               print("misses the shot")


class TieFigther(Starfighter):

     def __init__(self, name, pilot, location):
          super().__init__(name, pilot, location, 30)
          self.maximum_lasers = 2

     def attack(self, starfighter_obj):
          print(f"{self.name} fires on {starfighter_obj.name}")
          demage = self.maximum_lasers * 30
          starfighter_obj.takeDemage(demage)
          if starfighter_obj.hull_points <= 0:
               print(f"{self.name} destroyed {starfighter_obj.name}")

class TieAdvanced(TieFigther):
     def __init__(self, name, pilot, location):
          super().__init__(name, pilot, location)
          self.maximum_hull_points = 60
          self.maximum_lasers = 2
          self.maximum_shield_units = 60
          self.current_shield = self.maximum_shield_units

     def takeDemage(self, demage):
          if self.current_shield <= 0:
               self.hull_points = self.hull_points - demage
          else:
               if self.current_shield >= demage:
                    self.current_shield = self.current_shield - demage
               else:
                    self.current_shield = self.current_shield - demage
                    self.hull_points = self.hull_points + self.current_shield
                    self.current_shield = 0
          if self.hull_points < 0:
               print(self.name + " ejected safely")

     def attack(self, starfighter_obj):
          print(f"{self.name} fires on {starfighter_obj.name}")
          demage = self.maximum_lasers * 50
          starfighter_obj.takeDemage(demage)
          if starfighter_obj.hull_points <= 0:
               print(f"{self.name} destroyed {starfighter_obj.name}")

     def rechargeShields(self):
          self.current_shield = self.maximum_shield_units

     def forceSense(self, starfigther_obj):
          if self.pilot == "Darth Vader" and starfigther_obj.pilot == "Luke Skywalker":
               print("Darth Vader senses the force is strong with Luke Skywalker")
          elif self.pilot != "Darth Vader":
               print(f"{self.pilot} does not know hot to use the force")





xw1 = Xwing("Red three","Biggs Darklighter","Yavin-4")
xw2 = Xwing("Red five","Luke Skywalker","Yavin-4")
xw1.goto("Death Star")

fighter1 = TieFigther("Beta one", "Mook1", "Death Star")
fighter2 = TieFigther("Beta two", "Mook2", "Death Star")

fighter1.attack(xw1)
xw1.attack(fighter1)
xw2.attack(fighter2)

tie = TieAdvanced("Alpha one", "Darth Vader", "Death Star")
tie.attack(xw1)
tie.forceSense(xw2)
xw2.trenchRun()








