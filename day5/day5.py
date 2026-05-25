# #  LOOPS

#
# # for item in list_of_items:
#     # do something to each item
#
# fruits = ["Apple","Peach", "Pear"]
# for fruit in fruits:
#     # fruit is a temporarily variable here
#     print(fruit)
#     print(fruit + " pie")
# print(fruits)   # indentation is important
#
# # Highest Score exercise
#
# # Python is extremely number friendly, it has a lot of built-in functions to help us work with numbers
#
# student_scores = [150, 142, 120, 185, 78, 65, 149, 23, 67, 45, 98, 23]
# total_exam_score = sum(student_scores)
# print(total_exam_score)
#
# sum = 0
# score: int | Any
# for score in student_scores:
#     sum += score
# print(sum)
#
# max_score = max(student_scores)
# print(max_score)
#
# max_score = 0
# for score in student_scores:
#     if score > max_score:
#         max_score = score
# print("the biigest one is", max_score)
#
#
# max_value = 0
# values = [1, 2, 3, 4, 5, 71, 21, 34, 100, -2, -45, 56]
# for value in values:
#     if value > max_value:
#         max_value = value
# print(f"The max value is {max_value}")
#
#
# min_value = 0
# values = [1, 2, 3, 4, 5, 71, 21, 34, 100, -2, -45, 56]
# for value in values:
#     if value < min_value:
#         min_value = value
# print(f"Min value is {min_value}")
#
#
# # for item in list_of_items:
#     # Do something to each item
#
# # range function
# # for number in range(a, b):
# #     print(number)
#
# # the range function does not do anything by itself.
# # this function has to be used in conjunction with another function
#
# # Range Function with For Loop
# sum = 0
# for number in range(1, 101):
#     sum += number
# print(sum)

# FizzBuzz game
for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
