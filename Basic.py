#Basics
print("hello, world")

print("hello " + "John") #Space between last letter of first work and end quote

myName = "John"
myAge = 42
print(myName, "is", + myAge, "years old")

#======================================================
#Strings
print("hello"[1])   #Displays letter at the numeric postion (index), starting with 0
print(len("hello")) #Number of characters in string
print("hello"[1:4]) #Slicing (ends prior to last letter) ex. displays "ell"
#======================================================

#======================================================
#Math
print(1 + 1)
print(2 * 2)
print(2 - 1)
print(4 / 2)
print(2**2)   #Exponent
print(5 / 3)  #With decimal
print(5 // 3) #Without decimal
print(5 % 3)  #Rounded up
#======================================================

#======================================================
#Boolean
print(1 != 2) #True
print(1 == 1) #True
print(1 > 0)  #True
print(2 > 1)  #True
print(2 < 1)  #False

print(bool(1))     #True
print(bool(0))     #False
print(bool(""))    #False
print(bool("hi"))  #True
#======================================================

#======================================================
#Typcasting
x = int("5")   #Assigns type of variable as a number (int)
print(x)
print(type(x)) #Displays the type output (number/int)

myName = str("John") #Labels myName as a string
print(myName)
print(type(myName))  #Displays type of value assigned to variable (str)
#======================================================

#======================================================
#Condiitonals
x = 1
if x == 1:
    print("They are equal")


x = 2 + 2
if x == 4:
    print("This is correct")
else:
    print("This is incorrect")


myNumber = int(input("What is your favorite number?")) #Requires a numeric input from the user
if myNumber == 10:
    print("Valid Number")
elif myNumber == 9:
    print("close")
else:
    print("Invalid Response")


myName = str(input("What is your name?")) #Requires a string input from the user
if myName == "John":
    print("Correct name")
else:
    print("Incorrect Name")


#Compound Conditional
x = 1 # Since both X and Y are greater than 0, both are true statements
y = 2
if (x or y): #Only one has to be true
    print("x is true")
else:
    print("x is false")         
if (not x and y): #X can't equal 1 and y must equal 2
    print("y is true") #Since X does equal 1 then it skips to the else condition
else:
    print("y is false")

x = 1  # True
y = 0  # False
if x and y:
    print("Both x and y are True")  #Only X is true so skip to next condition
elif not x and not y:
    print("Both x and y are False") #Only X is false so skip to next condition
elif not x or not y:
    print("One of x or y is False") #One is false so print the resulting conditioning
#======================================================