# #helloworld print
#
# print("Hello world")
# print("My name is pooja","my age is 25")
# print(19)
# print(19+10)
# print('hello')
# print("hello")
# print('''hello''')
#
# #variables
#
# name = "pooja"
# age = 25
#
# print("my name is ",name)
# print("my age is :",age)
#
# print(type(age))
# print(type(name))

#print sum

# a = 10
# b = 20
# sum = a + b
# print(sum)

# a = 10
# b = 20
# diff = a - b
# print(diff)

#expression Execution
# (string and numeric values can operate together with (*)

# A,B = 2,4
# txt = "@"
# print(2*txt*4)
#
# #(string with string can operate with +)
# A,B = "2",3
# Txt = "@"
# print((A+Txt)*B)

#numeric values can operate with all arithmetic operators(+ - * / %)
A,B =2,3
C=4
print(A+B*C)

#arithmetic expression with integer and float will result in float
A,B = 10,5.0
c= A*B
print(c)

#result of division operator with 2 integers will be float
A,B = 2,3
c= A/B
print(c)

#ineger division with float and int will give int displayed as float
a,b = 1.5,3
c=a//b
print(c,a/b)

#floor gives closest integer, which is lesser than or equal to the float value

a,b = 12,5
c= a//b
print(c)

a,b = -12,5
c= a//b
print(c)

a,b = 12,-5
c= a//b
print(c)

#reminder is negative when denominator is negative ( (-) % (+) = (+) ) , ( (+) % (+) = (+) ), ( (+) % (-) = (-) ), ( (-) % (-) = (-) )
a,b = -5,2
c= a%b
print(c)

a,b = 5,2
c= a%b
print(c)

a,b = -5,-2
c= a%b
print(c)

a,b = 5,-2
c= a%b
print(c)

#comments
# single line = (#)
#multiple line comment ("""" comment """)

#input in python(taking input from user
#string input

"""name = input("name :")
print(name)

#int input
age = int(input("age :"))
print(age)

#float input
price = float(input("price :"))
print(price)

print("My name is", name,"and am", age,"years old")"""


# Operators

'''#AND
learned_python = True
has_degree = False

if learned_python and has_degree:           
    print('Shortlist the candidate for interview')  
    '''

# OR
'''
learned_python = False
has_degree = False

if learned_python or has_degree:
    print('Shortlist the candidate for interview')

AND - both conditions are true
OR - any one condition is true    '''

'''
learned_python = False
working_currently = True

if learned_python and not working_currently:
    print('Shortlist the candidate for interview')

    # TRUE TRUE = no value
    # False True = no value
    # FALSE FALSE = no value
    #TRUE FALSE= Prints statement  

#Comparision operator

marks =  35
if marks == 35 :
    print('Congo... u hav passed')
    '''
'''
name ='pooja'

if len(name) < 3:
    print('name is very short')
elif len(name) > 60:
    print('name is very long')
else:
    print('name is valid')
'''

# conditional statements
# if-elif-else
""" light = input("light color: ")

if light == "red":
     print("stop")
elif light == "green":
     print("go")
elif light == "yellow":
     print("wait")
else:
     print("light is broken") """

#single line ternary operator

""" food = input("food :")
eat = "yes" if food == "cake" else "no"
print(eat) """

""" food = input("food :")
print("sweet") if food== "cake" or food == "jalebi" else print("not sweet")"""

#clever if / ternary operator

age = int(input("age :"))
vote = ("no","yes") [age >= 18]
print(vote)


"""#to get single char from given statement
str = 'pooja bhakta'
print(str[7])   #starts from 0th index
print(str[-2])  #starts from end of the statement
print(str[3:8])   #range of line (start index : end index)
print(str[3:-3])"""

"""#formatted string
strng="MicroDegree"
print("Hi!....there welcome to " + strng + " Plz ask your Queries ") #one way
print(f"Hi!....there welcome to {strng} Plz ask your Queries") #another way
statement = f"Hi!....there welcome to {strng} Plz ask your Queries" #one more way
print(statement) """

""" import math

total = -20045.167
print(round(total))  #to get round figure
print(abs(total))#to get absolute value
print(pow(2,3))#power number
print(max(2277,1777,1000,1660,5673))#maximum number
print(math.sqrt(9))
amt = 5+(100 - 50)/10
print(amt) """

# length of string (using functions)

""" str1="pooja bhakta"
print(len(str1))   #length of the string
uppercase=str1.upper() #uppercase
print(uppercase)
print(uppercase.lower())
print(str1.upper().lower())
print(str1.find('ta')) #in which index its stored
print('x' in str1)
print('pooja' in str1)#true/false whether the string exists or not
print(str1.replace('bhakta','kamath')) """


