"""
Chapter 3 Exercise 2 : A function object is a value you can assign to a
variable or pass as an argument. For example, do_twice is a function that
takes a function object as an argument and calls it twice.

1. Type this example into a script and test it.
2. Modify do_twice so that it takes two arguments, a function object and a value,
and calls the function twice, passing the value as an argument.
3. Copy the definition of print_twice from earlier in this chapter to your script.
4. Use the modified version of do_twice to call print_twice twice, passing 'spam' as an
argument.
5. Define a new function called do_four that takes a function object and a value
and calls the function four times, passing the value as a parameter.
There should be only two statements in the body of this function, not four.

"""


def do_twice(f, x):
    f(x)
    f(x)


def print_twice(x):
    print(x)
    print(x)


do_twice(print_twice, "spam")


def do_four(f, x):
    do_twice(f, x)
    do_twice(f, x)


do_four(print_twice, "spam")


""""
Chapter 5 Exercise 3: If you are given three sticks, you may or may not be
 able to arrange them in a triangle. For example, if one of the sticks is 12 
 inches long and the other two are one inch long, you will not be able to get 
 the short sticks to meet in the middle. For any three lengths, there is a simple 
 test to see if it is possible to form a triangle: 
 
If any of the three lengths is greater than the sum of the other two, then you 
cannot form a triangle. Otherwise, you can. (If the sum of two lengths equals 
the third, they form what is called a “degenerate” triangle.)

1. Write a function named is_triangle that takes three integers as arguments, 
and that prints either “Yes” or “No”, depending on whether you can or cannot 
form a triangle from sticks with the given lengths.

2. Write a function that prompts the user to input three stick lengths, converts 
them to integers, and uses is_triangle to check whether sticks with the given 
lengths can form a triangle."""


def is_triangle(a, b, c):
    if a + b < c or a + c < b or b + c < a:
        print("No")
    else:
        print("Yes")


def get_input():
    a = input("Please provide the length of the first stick.\n")
    b = input("Please provide the length of the second stick.\n")
    c = input("Please provide the length of the third stick.\n")
    a = int(a)
    b = int(b)
    c = int(c)
    is_triangle(a, b, c)


get_input()


"""Chapter 8 Exercise 4: The following functions are all intended to check 
whether a string contains any lowercase letters, but at least some of them 
are wrong. For each function, describe what the function actually does 
(assuming that the parameter is a string)."""


def any_lowercase1(s):
    """ For every character in the argument, if the character is
    lowercase, than the function returns True, otherwise it returns False.
    The function is wrong as when a value is returned than the function
    quit, so it is not possible to check other values other than the first one.
    :param s: s
    :return: 'True' or 'False'
    """
    for c in s:
        if c.islower():
            return True
        else:
            return False


def any_lowercase2(s):
    """
    The function check whether the character 'c' is lowercase and return True or False.
    The function is wrong for two reasons: when a value is returned than the function
    quit, so it is not possible to check other values other than the first one + 'c' is
    a character and not the variable c.
    :param s: s
    :return: 'True' or 'False'
    """
    for c in s:
        if 'c'.islower():
            return 'True'
        else:
            return 'False'


def any_lowercase3(s):
    """
    The function check every character in the argument using the function
    islower() which return a boolean value. Such a boolean value is then
    assigned to a new variable, which will be returned when the for loop ends.
    :param s: s
    :return: flag
    """
    for c in s:
        flag = c.islower()
    return flag


def any_lowercase4(s):
    """
    The function check every character whether they are lowercase with the
    function islower and returns the boolean variable flag, whose value
    depends on the last character of the argument.
    Hence, the function cannot be used to detect lowercase characters in
    the argument.
    :param s:
    :return: flag
    """
    flag = False
    for c in s:
        flag = flag or c.islower()
    return flag


def any_lowercase5(s):
    """
    For every character in the argument, if the character is not lowercase,
    the function returns false.
    :param s:
    :return: False
    """
    for c in s:
        if not c.islower():
            print("no good")
            return False


"""Chapter 10 Exercise 6: Two words are anagrams if you can rearrange the letters 
from one to spell the other. Write a function called is_anagram that takes two strings 
and returns True if they are anagrams."""


def is_anagram(s1, s2):
    s1.lower()
    s2.lower()
    if sorted(s1) == sorted(s2):
        print("The words are anagrams")
        return True
    else:
        print("The words are not anagrams")


"""Chapter 10 Exercise 7: Write a function called has_duplicates that takes a 
list and returns True if there is any element that appears more than once. It 
should not modify the original list."""


def has_duplicates(list1):
    for i in range(len(list1)):
        for j in range(i + 1, len(list1)):
            if list1[i] == list1[j]:
                print("The list has duplicates.")
                return True



