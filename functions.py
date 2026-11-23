# This is the functions lesson
# Author: Hellen Pacheco
# Data: 9/15/2026

#import math
#from math import *
from math import sqrt

def greet(name, greeting="Hello"):
    print(greeting, name, "!")
    print("How are you doing?")


#greet("Anna")
#greet("Bob", "Bonjour")
#greet(name= "Maria", greeting= "Hola")


def greet(name, language='en'):
    if language == 'fr': # french
        message = "Bonjour, " + name + "!"
    elif language == 'es': # spanish
        message = "Hola, " + name + "!"
    elif language == 'pt': # portuguese
        message = "Oi, " + name + "!"
    else:
        message = "Hello, " + name + "!" # english
    return message

#print(greet("Anna"))
#print(greet("Bob", "fr"))
#print(greet(name= "Maria", language= "es"))

def greet2(name, language='en'):
    match language:
        case 'fr':
            message = "Bonjour," + name + "!"
        case 'es':
            message = "Hola," + name + "!"
        case 'pt':
            message = "Oi," + name + "!"
        case 'en':
            message = "Hello," + name + "!"        

def hypothenuse(side1, side2):
    '''returns the hypothenuse of the right triangle given the two sides adjacent to the right angle'''
    h = sqrt(side1**2 + side2**2)
    return h
'''
while True:
    side1 = float(input('Enter the first side: '))
    side2 = float(input('Enter the second side: '))
    if side1 <= 0 or side2 <=0:
        print("Goodbye")
        break
    else:
        print(f'The hypothenuse of a right triangle of sides {side1} and {side2} is {round(hypothenuse(side1, side2), 2)}.')
'''
def add(x, y):
    return x + y

print(add(add(3,4), add(4,5)))

#print(add(3, 4))
#print(add("Python", "3"))

def double(x):
    x *= 2
    return x

def double_list(l):
    for index in (range(len(l))):
        l[index] *= 2
    return l

x = 3
print(double(x), x)
my_list = [1,3,5]
print(double_list(my_list), my_list)

def print_sandwich(bread, meat, *args): 
    print(f'{meat} on {bread}', end=' ')
    if len(args) > 0: 
        print('with', end=' ') 
    for extra in args: 
        print(extra, end=' ') 
    print('')

print_sandwich('sourdough', 'chicken')
print_sandwich('sourdough', 'turkey')
print_sandwich('white', 'turkey', 'mayo')
print_sandwich('wheat', 'ham', 'mustard', 'tomato', 'lettuce')