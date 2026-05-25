# Data Types

# # String is a string of characters
# print("Hello"[0]) # <- subscripting
#
# # String
# print("123" + "345") # <- concatenation
#
# # Integer = Whole number
# print(123 + 345)
#
# # Large Integers
# print(123_456_789) # underscore is used to make the large number more readable, computer ignores underscores
# print(123456789)
#
#
# # Float = Floating Point Number
# print(3.1459)
#
# # Boolean
# print(True)
# print(False)
#
# print(len("12345"))
#
# # Type checking
# print(type("hello"))
# print("\n")
# # small assignment
# print(type("hello!"))
# print(type(1234))
# print(type(123_45.43))
# print(type(False))
#
# # Type Conversion, Type Casting
# print(int("124") + int("234"))
#
# print("Number of letters in your name: " + str(len(input("Enter your name"))))
#
# # longer version of exercise upper
# name_of_the_user = input("Enter your name")
# length_of_the_name = len(name_of_the_user)
#
# print(type("Number of letters in your name: ")) # str
# print(type(length_of_the_name)) # int
#
# print("Number of letters in your name: " + str(length_of_the_name))
#

# MATHEMATICAL OPERATIONS
print("My age: " + str(12))
print(123 + 456)
print(7 - 3)
print(3 * 2)
print(5 / 3) # when we are dividing things we are always ending up with float point numbers

# to obtain an integer number, we are using operator //
print(5 // 3)
print(2 ** 2)
print(2 ** 3)


# The priority of mathematical operations -> PEMDAS (Parentheses, Exponents, Multiplication, Division, Addition, and Subtraction
# ()
# **
# * OR /
# + OR -

# little exercise
print(3 * (3 + 3) / 3 - 3)


# types converting exercise
bmi = 84 / 1.65 ** 2
print(bmi)

print(int(bmi)) # floor the number -> just removing all the remaining decimal places, flooring it to the lowest whole number

print(round(bmi))   # rounding we'll round up or down one whole number depending on the first decimal place
print(round(bmi, 2))

# Assignment operators such as the addition assignment operator += will add
# the number on the right to the original value of the variable on the left and assign the new value to the variable

score = 0
# User scores a point
score += 1
print(score)

# f-strings
# To insert a variable or an expression into a string, we can use f-strings
print("Your score is " + str(score))

score = 0
height = 1.8
is_winning = True
print(f"Your score is = {score},and your height is {height}. You are winning is {is_winning}")