import string



"""
Exercise 10.11. Two words are a “reverse pair” if each is the reverse of the other. Write a program
that finds all the reverse pairs in the word list.
"""

def words_are_reversepair(word1: str, word2) -> bool:
    word1_length = len(word1)
    word2_length = len(word2)
    word2 = word2[::-1]
    if word1_length == word2_length:
        for i in range(word1_length):
            if word1[i].lower() != word2[i].lower():
                return False
    else:
        return False

    return True



def reverse_pair(word_list: list) -> set:
    reverse_pair = set()
    length = len(word_list)
    for i in range(length):
        for j in range((i+1), length):
            if words_are_reversepair(word_list[i], word_list[j]):
                reverse_pair.add(word_list[i])
                reverse_pair.add(word_list[j])
    return reverse_pair


"""
Exercise 11.4. If you did Exercise 10.7, you already have a function named has_duplicates that
takes a list as a parameter and returns True if there is any object that appears more than once in the
list.
"""

def has_duplicates(input):
    elements = {}
    for value in input:
        if value not in elements:
            elements[value] = value
    return elements


"""
Exercise 13.1. Write a program that reads a file, breaks each line into words, strips whitespace and
punctuation from the words, and converts them to lowercase.
Hint: The string module provides a string named whitespace, which contains space, tab, newline,
etc., and punctuation which contains the punctuation characters. Let’s see if we can make
Python swear:
>>> import string
>>> string.punctuation
'!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
"""

def read_file_and_strip_extras(file):
    with open(file, 'r') as file:
        lines = file.readlines()
        print(len(lines))

    special_dict = {}
    for element in string.punctuation:
        special_dict[ord(element)] = ord(' ')

    print(special_dict)
    for line in lines:
        line = line.translate(special_dict)
        line = line.strip()
        line = line.replace(' ', '')
        line = line.lower()
        print(line)




def main():
    #print("Running Main Function....")
    #result = reverse_pair(['asdf', 'fdsa', 'asd', 'asf', 'asd', 'asdf'])
    #print('Total reverse pairs = {} .The reverse pair are :{}'.format(len(result), result))
    #print(has_duplicates([1,2,'a',2,'a',3, 4]))

    read_file_and_strip_extras('dummy.txt')


if __name__ == "__main__":
    main()