# programming_dictionary = {
#     "Bug": "An error in a program that prevents the program from running as expected.",
#     "Function": "A piece of code that you can easily call over and over again.",
# }
#
# # print(programming_dictionary["Bug"])
#
# programming_dictionary["Loop"] = "The action of doing something over and over again."
# # print(programming_dictionary["Loop"])
#
#
# empty_dictionary = {}
#
# # Wipe an existing dictionary
#
# # programing_dictionary = {}
# # print(programming_dictionary)
#
# # Edit an item in a dictionary
# programming_dictionary["Bug"]  = "A moth in your computer "
# # print(programming_dictionary)
#
# # Loop through a dictionary
# for key in programming_dictionary:
#     print(key)
#     print(programming_dictionary[key])
#




# second attempt

programming_dictionary = {
    "Bug": "An error in a program that prevents the program from running as expected.",
    "Function": "A piece of code that you can easily call over and over again.",

}


print(programming_dictionary["Function"])

programming_dictionary["Loop"] =  "The action of doing something over and over again."


empty_dictionary = {}


# Wipe an existing dictionary

# Loop through a dictionary

for thing in programming_dictionary:
    print(thing)
# -> it`s gonna print all keys
for key in programming_dictionary:
    print(key)
    print(programming_dictionary[key])




student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

student_grades = {}
for key in student_scores:
    print(key)
    if student_scores[key] >= 91:
        student_grades[key] = 'outstanding'
    elif student_scores[key] >= 81:
        student_grades[key] = 'exceeds expectations'
    elif student_scores[key] >= 71:
        student_grades[key] = 'acceptable'
    elif student_scores[key] <= 70:
        student_grades[key] = 'fail'
print(student_grades)



