# import random
#
# from art import logo
#
#
# def play_game():
#     print(logo)
#     # The function to calculate score
#     def calculate_score(cards_list):
#         ''' Calculate the score of a given list of cards '''
#         score = sum(cards_list)
#         # the Ace rule logic
#         while score > 21 and 11 in cards_list:
#             cards_list.remove(11)
#             cards_list.append(1)
#             score = sum(cards_list)
#         return score
#
#     def compare(user_score, computer_score):
#         '''Compares the final score to determine the winner'''
#         if user_score == computer_score:
#             return "It's a draw!🙃"
#         elif computer_score == 21:
#             return "Computer has Blackjack! You lose!😱"
#         elif user_score == 21:
#             return "You have Blackjack! You win!😎"
#         elif user_score > 21:
#             return "You went over 21! You lose!😭"
#         elif computer_score > 21:
#             return "Computer went over 21! You win!😁"
#         elif user_score > computer_score:
#             return "You score is higher! You win!😃"
#         else:
#             return "Computer's score is higher. You lose!😤"
#
#     # Initialization
#     is_game_over = False
#     # setup the deck
#     cards  = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
#     # input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
#
#
#     # Deal hands
#     user_cards = random.sample(cards, 2)
#     computer_cards = random.sample(cards, 2)
#
#
#     # Using the function to calculate the scores
#     user_score = calculate_score(user_cards)
#     computer_score = calculate_score(computer_cards)
#
#     print(f"Your cards: {user_cards}, current score: {user_score}")
#     print(f"Computer's first card: {computer_cards[0]}")
#     # print(f"Computer`s cards: {computer_cards}")
#
#     # BLACKJACK check
#
#     # 3. Requirement: Detect BlackJack (Ace + 10-value card = 21)
#     # In my list, 11 is the Ace
#     user_has_blackjack = (user_score == 21)
#     computer_has_blackjack = (computer_score == 21)
#
#     # 4. Logic for win/loss based on a specific requirement
#     if computer_has_blackjack:
#         print(f"Computer has blackjack {computer_cards}! You lose.")
#         is_game_over = True
#     elif user_has_blackjack:
#         print(f"You have blackjack {user_cards}! You win!")
#         is_game_over = True
#     else:
#         print("No one has BlackJack. Continue play..")
#
#     # old version of code
#         # while user_score > 21 and 11 in user_cards:
#         #     user_cards.remove(11)
#         #     user_cards.append(1)
#         #     user_score = sum(user_cards)
#         #
#         # while computer_score > 21 and 11 in computer_cards:
#         #     computer_cards.remove(11)
#         #     computer_cards.append(1)
#         #     computer_score = sum(computer_cards)
#         #
#         # if user_score > 21:
#         #     print("You went over 21! You lose.")
#         #     is_game_over = True
#         #
#         # if computer_score > 21:
#         #     print("Computer went over! You win! 😁")
#         #     is_game_over = True
#
#     # the Game Loop
#     while not is_game_over:
#         # Asking the user
#         choice = input("Type 'y' to get another card, type 'n' to pass: ")
#
#         # Drawing another card
#         if choice == 'y':
#             user_cards.append(random.choice(cards))
#             user_score = calculate_score(user_cards)
#             print(f"Your cards: {user_cards}, current score: {user_score}")
#
#             if user_score > 21:
#                 print("You went over 21! You lose.")
#                 is_game_over = True
#         else:
#             # User typed 'n', so their turn is over
#             is_game_over = True
#     if user_score <= 21:
#         while computer_score < 17:
#             computer_cards.append(random.choice(cards))
#             computer_score = calculate_score(computer_cards)
#
#     print(f"Your final score: {user_score}, final cards: {user_cards}")
#     print(f"Computer's final card: {computer_score}, final cards: {computer_cards}")
#
#     print(compare(user_score, computer_score))
#
# while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == 'y':
#     play_game()
#     print("\n" * 100)
#




# ---------------------------------------------------------------------------------
import random
from art import logo
def deal_card():
    """Returns a random card from the deck"""
    cards = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    """Take a list of cards and return the score calculated from cards"""
    if sum(cards) == 21 and len(cards) == 2:
        return 0    # we can indicate that the user or the computer has got a score of a Blackjack
    if 11 in cards and sum(cards) == 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(u_score, c_score):
    if u_score == c_score:
        return "Draw"
    elif c_score == 0:
        return "Lose, opponent has Blackjack"
    elif u_score == 0:
        return "Win, with a Blackjack"
    elif u_score > 21:
        return "You went over. You lose"
    elif c_score > 21:
        return "Opponent went over. You win"
    elif u_score > c_score:
        return "You win"
    else:
        return "You lose"
def play_game():
    print(logo)
    user_cards = []
    computer_cards = []
    computer_score = -1
    user_score = -1
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    # the first while loop is for the user so that they can continue taking cards
    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ")
            if user_should_deal == 'y':
                user_cards.append(deal_card())
            else:
                is_game_over = True

    # the second while loop is for the computer so that the dealer can follow their strategy
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))


while input("Do you want to play a game of Blackjack again? Type 'y' or 'n': ") == "y":
    print("\n" * 20)
    play_game()