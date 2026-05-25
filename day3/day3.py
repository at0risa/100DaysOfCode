# rollercoaster program
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Child tickets are $5")
    elif age <= 18:
        bill = 7
        print("Youth tickets are $7")

    elif 45 <= age <= 55:
        print("Everything is going to be ok. Have a free ride on us!")
        bill = 0

    else:
        bill = 12
        print("Adult tickets are $12")

    wants_photo = input("Do you want to have a photo take? Type y for Yes and n for No.")
    if wants_photo == 'y':
        # Add $3 to their bill
        bill += 3

    print(f"Your final bill is {bill}")
else:
    print("Sorry you have to grow taller before you can ride!")

# Modulo Operator
# 10 % 5 -> it works out what is the remainder after the division
print(10 % 4)

user_input = int(input("Enter your number: "))
if user_input % 2 == 0:
    print(f"Your number - {user_input} is even")
else:
    print(f"Your number - {user_input} is odd")

# Task: Python Pizza Delivery

print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

# small_pizza = 15
# medium_pizza = 20
# large_pizza = 25

# todo: work out how much they need to pay based on their size choice
bill = 0
if size == 'S':
    bill += 15

elif size == 'M':
    bill += 20
elif size == 'L':
    bill += 25
else:
    print("You typed the wrong inputs.")

# todo: work out how much to add to their bill based on their pepperoni choice.
if pepperoni == 'Y':
    if size == 'S':
        bill += 2
    else:
        bill += 3

# todo: work out their final amount based on whether if they want extra cheesde.
if extra_cheese == 'Y':
    bill += 1
print(f"Your final bill is ${bill}")

