import random

#
# random_integer = (random.randint(1, 10))
# print(random_integer)

# This is known as a semi-open range, always includes 0, but may never include 1. We can multiply that

# random_number_0_to_1 = random.random() * 10
# print(random_number_0_to_1)
#
# This one can vary depending on the rounding of the upper bound, them we may get the upper bound, we may not
# random_float = random.uniform(1, 10)
# print(random_float)

# Heads or Tails program

random_number = random.randint(0,1)
if random_number == 0:
    print("Heads")
else:
    print("Tails")

# Lists
states_of_america = ["Delaware", "Pennsylvania"]
states_of_america[1] = "Pencilvania"
# to add the item in the end of the list
states_of_america.append("Sofialand")
states_of_america.extend(["Ebbalend", "Abelland"])
print(states_of_america)

# Random item from the list
# The game, who will pay the bill?
# first option
friends = ["Alice", "Bob", "Charlie", "David", "Emmanuel"]
print(random.choice(friends))

# second option
random_index = random.randint(0,4)
print(friends[random_index])


states_of_america = ["Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado",
    "Connecticut", "Delaware", "Florida", "Georgia", "Hawaii", "Idaho",
    "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana",
    "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota",
    "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada",
    "New Hampshire", "New Jersey", "New Mexico", "New York",
    "North Carolina", "North Dakota", "Ohio", "Oklahoma", "Oregon",
    "Pennsylvania", "Rhode Island", "South Carolina", "South Dakota",
    "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington",
    "West Virginia", "Wisconsin", "Wyoming"
]

num_of_states = len(states_of_america)
print(states_of_america[num_of_states - 1]) # to avoid the index going out of range

# dirty_dozen = ["Strawberries", "Spinach", "Kale", "Nectarines", "Grapes", "Peaches", "Cherries", "Pears", "Tomatoes", "Celery", "Potatoes"]

fruits = ["Strawberries", "Nectarines", "Grapes", "Peaches", "Cherries", "Pears"]
vegetables = ["Spinach", "Kale", "Tomatoes", "Celery", "Potatoes" ]

dirty_dozen = [fruits, vegetables]
print(dirty_dozen[0][1])






