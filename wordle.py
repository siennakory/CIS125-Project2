import random
import sys

def main():
        Game = Wordle()
        Game.gamestart()

class Wordle:
    wordbank = {}
    valid_words = []
    
    wordkey = 0
    wordchoice = []

    iterwordchoice = []

    tries = 0
    
    w1 = ""
    w2 = ""
    w3 = ""
    w4 = ""
    w5 = ""

    w1stat = "_"
    w2stat = "_"
    w3stat = "_"
    w4stat = "_"
    w5stat = "_"

    wc1 = ""
    wc2 = ""
    wc3 = ""
    wc4 = ""
    wc5 = ""

    board = " _ _ _ _ _"

    def __init__(self):
        count = 0
        with open("uniq5.txt", "r") as dictionary:
            for line in dictionary:
                count += 1
                self.wordbank[str(count)] = line.rstrip()
                self.valid_words.append(line.rstrip())
        
            self.tries = 0

            self.board = " _ _ _ _ _ - _ _ _ _ _ "

            self.wordkey = str(random.randrange(count))
            self.wordchoice = list(self.wordbank[self.wordkey])

            self.wc1 = self.wordchoice[0]
            self.wc2 = self.wordchoice[1]
            self.wc3 = self.wordchoice[2]
            self.wc4 = self.wordchoice[3]
            self.wc5 = self.wordchoice[4]

            print("Welcome to Wordle\nIf you'd like to end the game at any time type STOP.")

            print(self.board)

            self.board = ""

    def gamestart(self):
        self.iterwordchoice = []
        for str in self.wordchoice:
            self.iterwordchoice.append(str)

        playerguess = (input("What is your guess? (Only five letters with no spaces accepted.)...  "))

        if (playerguess == "STOP"):
            sys.exit("PROGRAM STOPPED SUCCESSFULLY")
        
        if ((playerguess in self.valid_words) == False):
            print("That is not a valid choice. Please try again.")
            self.gamestart()


        playerguess = list(playerguess)

        count = 0

        for str in playerguess:
            count += 1

        if (count > 5) or (count < 5):
            print("That is not a valid choice. Please try again.")
            self.gamestart()

        self.w1stat = "_"
        self.w2stat = "_"
        self.w3stat = "_"
        self.w4stat = "_"
        self.w5stat = "_"

        self.w1 = playerguess[0].lower()
        self.w2 = playerguess[1].lower()
        self.w3 = playerguess[2].lower()
        self.w4 = playerguess[3].lower()
        self.w5 = playerguess[4].lower()

        if (self.w1 == self.wc1):
            self.w1stat = "g"
            self.iterwordchoice.remove(self.w1)
        if (self.w2 == self.wc2):
            self.w2stat = "g"
            self.iterwordchoice.remove(self.w2)
        if (self.w3 == self.wc3):
            self.w3stat = "g"
            self.iterwordchoice.remove(self.w3)
        if (self.w4 == self.wc4):
            self.w4stat = "g"
            self.iterwordchoice.remove(self.w4)
        if (self.w5 == self.wc5):
            self.w5stat = "g"
            self.iterwordchoice.remove(self.w5)

        if self.w1 in self.iterwordchoice:
            self.w1stat = "y"
            self.iterwordchoice.remove(self.w1)
        if self.w2 in self.iterwordchoice:
            self.w2stat = "y"
            self.iterwordchoice.remove(self.w2)
        if self.w3 in self.iterwordchoice:
            self.w3stat = "y"
            self.iterwordchoice.remove(self.w3)
        if self.w4 in self.iterwordchoice:
            self.w4stat = "y"
            self.iterwordchoice.remove(self.w4)
        if self.w5 in self.iterwordchoice:
            self.w5stat = "y"
            self.iterwordchoice.remove(self.w5)

        if (self.w1stat == "g"):
            if (self.w2stat == "g"):
                if (self.w3stat == "g"):
                    if (self.w4stat == "g"):
                        if (self.w5stat == "g"):
                            print("YOU WIN")
                            self.y_n_input()

        self.tries += 1

        self.board += self.w1 + " " + self.w2 + " " + self.w3 + " " + self.w4 + " " + self.w5 + " - " + self.w1stat + " " + self.w2stat + " " + self.w3stat + " " + self.w4stat + " " + self.w5stat + " \n"

        print(self.board)

        if (self.tries == 6):
            print('YOU LOSE - THE WORD WAS "' + self.wordbank[self.wordkey] + '"')
            self.y_n_input()
        else:
            self.gamestart()

    def y_n_input(self):
        y_n = input("Would you like to play again? (Type Y or N)...  ")
        
        if (y_n == "Y") or (y_n == "y"):
            main()
        elif (y_n == "N") or (y_n == "n"):
            print("GOODBYE")
        elif (y_n == "STOP"):
            print("PROGRAM STOPPED SUCCESSFULLY")
        else:
            print("That is not a valid choice. Please try again.")
            self.y_n_input()
            

main()      