import random
rock = (
"""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")

# Paper
paper = (
"""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")

# Scissors
scissors = (
"""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")

user_input = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors "))
game_signs = [rock, paper, scissors]
computer_choice = random.randint(0,2)
if user_input >= 3 or user_input < 0:
    print("Invalid number, you lose!")
else: print(game_signs[user_input])

print("Computer chose: ")
print(game_signs[computer_choice])
# if user_input == 0 and computer_choice == 1:
#     print("Computer wins")
if user_input == computer_choice:
    print("Friendship wins!")
elif user_input == 0 and computer_choice == 2:
    print("You win")
elif computer_choice == 0 and user_input == 2:
    print("Computer wins")

elif user_input > computer_choice:
    # 2 > 1 scissors > paper
    # 1 > 0 paper > rock
    # 2 > 0 scissors > rock # WRONG
    print("You win!")

elif computer_choice > user_input:
    print("Computer wins")
