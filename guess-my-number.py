import random

def main():
    game_mode = input("Would you like to pick a number for me to guess, or guess the number yourself? (type P for pick or G for guess)")
    if (game_mode == "P") or (game_mode == "p"):
        game_init = CPU_Guess()
    elif (game_mode == "G") or (game_mode == "g"):
        game_init = Player_Guess()
    else:
        print("That is not a valid selection, please type P or G.   ")
        main()

    game_init.start_game()

class Player_Guess:
    my_number = 0
    bottom_range = 0
    top_range = 0

    def __init__(self):
        self.bottom_range = 0
        self.top_range = 0

    def start_game(self):
        self.bottom_range = int(input("What is the lowest my number can be?  "))
        self.top_range = int(input("What is the highest my number can be?  "))
        self.my_number = random.randrange(self.bottom_range, self.top_range)

        self.guess_my_number()

    def guess_my_number(self):
        self.your_guess = int(input("Guess my number...  "))

        while (self.your_guess != self.my_number):
            if (self.your_guess > self.my_number):
                self.your_guess = input("Lower...  ")
            elif (self.your_guess < self.my_number):
                self.your_guess = input("Higher...  ")
            elif (self.your_guess < self.bottom_range) or (int(self.your_guess) > self.top_range):
                self.your_guess = input("That number is outside of your range, please try again...  ")
            elif (type(self.your_guess) == float):
                self.your_guess = input("Don't use decimals in your guess, please try again...  ")
            elif (type(self.your_guess) != int):
                self.your_guess = input("You should guess a number, please try again...  ")
            else:
                self.your_guess = input("Sorry I don't understand that. Please type one number with numerical characters within your provided range...  ")
            
            print("You've guessed my number!")

            y_n = input("Would you like to play again? (Type Y or N)...  ")

            if (y_n == "Y"):
                main()

class CPU_Guess: #this object contains information and functions for a game where the player comes up with a number and the computer guesses.
    my_number = 0
    bottom_range = 0
    top_range = 0

    def __init__(self):
        self.bottom_range = 0
        self.top_range = 0

    def start_game(self): #This function sets up the guessing range for the program and gives the player instructions regarding what responses the program will take while playing.
        self.bottom_range = int(input("What is the lowest your number can be?  "))
        self.top_range = int(input("What is the highest your number can be?  "))
        print('Okay, now think of a number in that range. Use "Higher" or "Lower" to tell me if my guess is wrong. Use "Yes" to tell me when I guess your number.')

        self.guess_my_number()

    def guess_my_number(self): #This funstion generates a guess and collects a response from the user, using that response it either alters the guessing range based on a "Higher" or "Lower" response, or runs a block of code to check if the player wants to restart the game.
        self.cpu_guess = random.randrange(self.bottom_range, self.top_range)
        self.your_response = input("Is your number " + str(self.cpu_guess) + "?   ")

        if (self.your_response == "yes") or (self.your_response == "YES") or (self.your_response == "Yes"):
            print("Yay! I guessed your number!")

            y_n = input("Would you like to play again? (Type Y or N)...  ")

            if (y_n == "Y"):
                main()
        elif ((self.your_response == "Higher") or (self.your_response == "higher") or (self.your_response == "HIGHER")):
            if (self.cpu_guess >= self.top_range):
                print("That's impossible. You said your number was higher than " + str(self.top_range + 1) + ". Please try again...")
                self.try_again()
            else:
                self.bottom_range = self.cpu_guess + 1
                print("I'll try again...")
                self.guess_my_number()
        elif ((self.your_response == "Lower") or (self.your_response == "lower") or (self.your_response == "LOWER")):
            if (self.cpu_guess <= self.bottom_range):
                print("That's impossible. You said your number was lower than than " + str(self.bottom_range - 1) + ". Please try again...")
                self.try_again()
            else:
                self.top_range = self.cpu_guess - 1
                print("I'll try again...")
                self.guess_my_number()
        else:
            print("That's not a valid response. Please check your spelling and try again...")

    def try_again(self): #This function exists because if you ran the guess_my_number function again it would generate a new guess and the goal is to replay the same guess and turn to get a valid response.
        self.your_response = int(input("Is your number " + str(self.cpu_guess) + "?   "))

        if (self.your_response == "yes") or (self.your_response == "YES") or (self.your_response == "Yes"):
            print("Yay! I guessed your number!")

            y_n = input("Would you like to play again? (Type Y or N)...  ")

            if (y_n == "Y"):
                main()
        elif ((self.your_response == "Higher") or (self.your_response == "higher") or (self.your_response == "HIGHER")):
            self.bottom_range = self.cpu_guess
            print("I'll try again...")
            self.guess_my_number()
        elif ((self.your_response == "Lower") or (self.your_response == "lower") or (self.your_response == "LOWER")):
            self.top_range = self.cpu_guess
            print("I'll try again...")
            self.guess_my_number()
        else:
            print("That's not a valid response. Please check your spelling and try again...")



main()
