import random
import sys 
'''
sys.exit() is used to create a kill switch throughout the game to end the program manually in case of uncaught bugs. 
There were several bugs in early version of the game that would keep the user in a loop of retry errors and never close
the program so this prevents users from getting stuck in the game.
'''

def main():
    game_type = input("Do you have a saved game? (Type Y or N)   ")
    if (game_type == "Y") or (game_type == "y"):
        user_set_game()
    elif (game_type == "N") or (game_type == "n"):
        new_user_set_game()
    elif (game_type == "STOP"):
        sys.exit("PROGRAM STOPPED SUCCESSFULLY")
    else:
        print("That is not a valid choice. Please try again.")
        main()
            
def new_user_set_game():
    username = input("Choose a username...   ")

    if (username == "STOP"):
        sys.exit("PROGRAM STOPPED SUCCESSFULLY")

    pxo = input("NEW GAME\nIf you want to end the game at any time type STOP.\nIf you want to save your game at any time type SAVE.\nDo you want to be Xs or Os. (Type X or O)...  ")

    if (pxo == "X") or (pxo == "x"):
        pxo = "X"
        Game = TicTacToe(pxo, username)
    elif (pxo == "O") or (pxo == "o"):
        pxo = "O"
        Game = TicTacToe(pxo, username)
    elif (pxo == "STOP"):
            sys.exit("PROGRAM STOPPED SUCCESSFULLY")
    else:
        print("That is not a valid choice. Please try again.")
        new_user_set_game(username)

    Game.gamestart()

def user_set_game():
    username = input("What is your username?   ")

    if (username == "STOP"):
        sys.exit("PROGRAM STOPPED SUCCESSFULLY")
    
    choices = []
    a = " "
    b = " "
    c = " "
    d = " "
    e = " "
    f = " "
    g = " "
    h = " "
    i = " "
    with open((username + "x.txt"), "r") as gamesave:
        for line in gamesave:
            line = line.rstrip()
            if (line == "a1"):
                a = "X"
            elif (line == "b1"):
                b = "X"
            elif (line == "c1"):
                c = "X"
            elif (line == "a2"):
                d = "X"
            elif (line == "b2"):
                e = "X"
            elif (line == "c2"):
                f = "X"
            elif (line == "a3"):
                g = "X"
            elif (line == "b3"):
                h = "X"
            elif (line == "c3"):
                i = "X"
    with open((username + "o.txt"), "r") as gamesave:
        for line in gamesave:
            line = line.rstrip()
            if (line == "a1"):
                a = "O"
            elif (line == "b1"):
                b = "O"
            elif (line == "c1"):
                c = "O"
            elif (line == "a2"):
                d = "O"
            elif (line == "b2"):
                e = "O"
            elif (line == "c2"):
                f = "O"
            elif (line == "a3"):
                g = "O"
            elif (line == "b3"):
                h = "O"
            elif (line == "c3"):
                i = "O"
    with open((username + "choices.txt"), "r") as gamesave:
        for line in gamesave:
            choices.append(line.rstrip())
    pxo = input("SAVED GAME\nWere you playing Xs or Os? (Type X or O)   ")
    if (pxo == "X") or (pxo == "x"):
        pxo = "X"
        Game = TicTacToe(pxo, username)
        Game.player = "X"
        Game.cpu = "O"
        Game.play_choices = choices
        Game.a = a
        Game.b = b
        Game.c = c
        Game.d = d
        Game.e = e
        Game.f = f
        Game.g = g
        Game.h = h
        Game.i = i
        if (a == "X"):
            Game.win_abc += 1
            Game.win_adg += 1
            Game.win_aei += 1
        if (b == "X"):
            Game.win_abc += 1
            Game.win_beh += 1
        if (c == "X"):
            Game.win_abc += 1
            Game.win_ceg += 1
            Game.win_cfi += 1
        if (d == "X"):
            Game.win_adg += 1
            Game.win_def += 1
        if (e == "X"):
            Game.win_aei += 1
            Game.win_beh += 1
            Game.win_ceg += 1
            Game.win_def += 1
        if (f == "X"):
            Game.win_cfi += 1
            Game.win_def += 1
        if (g == "X"):
            Game.win_ghi += 1
            Game.win_adg += 1
            Game.win_ceg += 1
        if (h == "X"):
            Game.win_ghi += 1
            Game.win_beh += 1
        if (i == "X"):
            Game.win_aei += 1
            Game.win_cfi += 1
            Game.win_ghi += 1

        if (a == "O"):
            Game.win_abc -= 1
            Game.win_adg -= 1
            Game.win_aei -= 1
        if (b == "O"):
            Game.win_abc -= 1
            Game.win_beh -= 1
        if (c == "O"):
            Game.win_abc -= 1
            Game.win_ceg -= 1
            Game.win_cfi -= 1
        if (d == "O"):
            Game.win_adg -= 1
            Game.win_def -= 1
        if (e == "O"):
            Game.win_aei -= 1
            Game.win_beh -= 1
            Game.win_ceg -= 1
            Game.win_def -= 1
        if (f == "O"):
            Game.win_cfi -= 1
            Game.win_def -= 1
        if (g == "O"):
            Game.win_ghi -= 1
            Game.win_adg -= 1
            Game.win_ceg -= 1
        if (h == "O"):
            Game.win_ghi -= 1
            Game.win_beh -= 1
        if (i == "O"):
            Game.win_aei -= 1
            Game.win_cfi -= 1
            Game.win_ghi -= 1
        Game.playerturn()
        
    elif (pxo == "O") or (pxo == "o"):
        pxo = "O"
        Game = TicTacToe(pxo, username)
        Game.player = "O"
        Game.cpu = "X"
        Game.play_choices = choices
        Game.a = a
        Game.b = b
        Game.c = c
        Game.d = d
        Game.e = e
        Game.f = f
        Game.g = g
        Game.h = h
        Game.i = i
        if (a == "O"):
            Game.win_abc += 1
            Game.win_adg += 1
            Game.win_aei += 1
        if (b == "O"):
            Game.win_abc += 1
            Game.win_beh += 1
        elif (c == "O"):
            Game.win_abc += 1
            Game.win_ceg += 1
            Game.win_cfi += 1
        elif (d == "O"):
            Game.win_adg += 1
            Game.win_def += 1
        elif (e == "O"):
            Game.win_aei += 1
            Game.win_beh += 1
            Game.win_ceg += 1
            Game.win_def += 1
        elif (f == "O"):
            Game.win_cfi += 1
            Game.win_def += 1
        elif (g == "O"):
            Game.win_ghi += 1
            Game.win_adg += 1
            Game.win_ceg += 1
        elif (h == "O"):
            Game.win_ghi += 1
            Game.win_beh += 1
        elif (i == "O"):
            Game.win_aei += 1
            Game.win_cfi += 1
            Game.win_ghi += 1

        if (a == "X"):
            Game.win_abc -= 1
            Game.win_adg -= 1
            Game.win_aei -= 1
        if (b == "X"):
            Game.win_abc -= 1
            Game.win_beh -= 1
        if (c == "X"):
            Game.win_abc -= 1
            Game.win_ceg -= 1
            Game.win_cfi -= 1
        if (d == "X"):
            Game.win_adg -= 1
            Game.win_def -= 1
        if (e == "X"):
            Game.win_aei -= 1
            Game.win_beh -= 1
            Game.win_ceg -= 1
            Game.win_def -= 1
        if (f == "X"):
            Game.win_cfi -= 1
            Game.win_def -= 1
        if (g == "X"):
            Game.win_ghi -= 1
            Game.win_adg -= 1
            Game.win_ceg -= 1
        if (h == "X"):
            Game.win_ghi -= 1
            Game.win_beh -= 1
        if (i == "X"):
            Game.win_aei -= 1
            Game.win_cfi -= 1
            Game.win_ghi -= 1
        Game.playerturn()
    elif (pxo == "STOP"):
            sys.exit("PROGRAM STOPPED SUCCESSFULLY")
    else:
        print("That is not a valid choice. Please try again.")
        user_set_game(username)

class TicTacToe:
    username = ""

    player = ""

    cpu = ""

    play_choices = []

    a = ""
    b = ""
    c = ""

    d = ""
    e = ""
    f = ""

    g = ""
    h = ""
    i = ""

    win_abc = 0
    win_def = 0
    win_ghi = 0
    win_adg = 0
    win_beh = 0
    win_cfi = 0
    win_aei = 0
    win_ceg = 0

    board = ""

    player_win = False

    cpu_win = False

    def __init__(self, pxo, user):
        self.username = user

        self.a = " "
        self.b = " "
        self.c = " "

        self.d = " "
        self.e = " "
        self.f = " "

        self.g = " "
        self.h = " "
        self.i = " "

        self.win_abc = 0
        self.win_def = 0
        self.win_ghi = 0
        self.win_adg = 0
        self.win_beh = 0
        self.win_cfi = 0
        self.win_aei = 0
        self.win_ceg = 0

        self.player = pxo

        self.board = "   a   b   c\n1  " + self.a + " | " + self.b + " | " + self.c + "\n2  " + self.d + " | " + self.e + " | " + self.f + "\n3  " + self.g + " | " + self.h + " | " + self.i

        self.player_win = False
        self.cpu_win = False

    def gamestart(self):  
        self.play_choices = ["a1", "b1", "c1", "a2", "b2", "c2", "a3", "b3", "c3"]

        if (self.player == "X"):
            self.cpu = "O"
            self.playerturn()
        elif (self.player == "O"):
            self.cpu = "X"
            self.cputurn()

    def playerturn(self):
        self.board = "   a   b   c\n1  " + self.a + " | " + self.b + " | " + self.c + "\n2  " + self.d + " | " + self.e + " | " + self.f + "\n3  " + self.g + " | " + self.h + " | " + self.i
        print(self.board)
        print("Player's Turn:")
        playerchoice = input("Where would you like your " + self.player + "?...  ")

        if (playerchoice == "SAVE"):
            self.save_game()

        if (playerchoice == "STOP"):
            sys.exit("PROGRAM STOPPED SUCCESSFULLY")

        if ((playerchoice in self.play_choices) == False):
            print("That spot is already in use. Please try again.")
            self.playerturn()

        if (playerchoice == "a1"):
            self.a = self.player
            self.play_choices.remove("a1")
            self.win_abc += 1
            self.win_adg += 1
            self.win_aei += 1
        elif (playerchoice == "b1"):
            self.b = self.player
            self.play_choices.remove("b1")
            self.win_abc += 1
            self.win_beh += 1
        elif (playerchoice == "c1"):
            self.c = self.player
            self.play_choices.remove("c1")
            self.win_abc += 1
            self.win_ceg += 1
            self.win_cfi += 1
        elif (playerchoice == "a2"):
            self.d = self.player
            self.play_choices.remove("a2")
            self.win_adg += 1
            self.win_def += 1
        elif (playerchoice == "b2"):
            self.e = self.player
            self.play_choices.remove("b2")
            self.win_aei += 1
            self.win_beh += 1
            self.win_ceg += 1
            self.win_def += 1
        elif (playerchoice == "c2"):
            self.f = self.player
            self.play_choices.remove("c2")
            self.win_cfi += 1
            self.win_def += 1
        elif (playerchoice == "a3"):
            self.g = self.player
            self.play_choices.remove("a3")
            self.win_ghi += 1
            self.win_adg += 1
            self.win_ceg += 1
        elif (playerchoice == "b3"):
            self.h = self.player
            self.play_choices.remove("b3")
            self.win_ghi += 1
            self.win_beh += 1
        elif (playerchoice == "c3"):
            self.i = self.player
            self.play_choices.remove("c3")
            self.win_aei += 1
            self.win_cfi += 1
            self.win_ghi += 1
        else:
            print("That is not a valid choice. Please try again.")
            self.playerturn()

        self.board = "   a   b   c\n1  " + self.a + " | " + self.b + " | " + self.c + "\n2  " + self.d + " | " + self.e + " | " + self.f + "\n3  " + self.g + " | " + self.h + " | " + self.i

        print(self.board)

        if (self.win_abc == 3):
            self.player_win = True
        elif (self.win_def == 3):
            self.player_win = True
        elif (self.win_ghi == 3):
            self.player_win = True
        elif (self.win_adg == 3):
            self.player_win = True
        elif (self.win_beh == 3):
            self.player_win = True
        elif (self.win_cfi == 3):
            self.player_win = True
        elif (self.win_aei == 3):
            self.player_win = True
        elif (self.win_ceg == 3):
            self.player_win = True

        if (self.player_win == True):
            print("YOU WIN")
            self.y_n_input()
        elif (self.play_choices == []):
            print("TIE")
            self.y_n_input()
        else:
            self.cputurn()

    def cputurn(self):
        print("Computer's Turn:")
        cpuchoice = random.choice(self.play_choices)

        if (cpuchoice == "a1"):
            self.a = self.cpu
            self.play_choices.remove("a1")
            self.win_abc -= 1
            self.win_adg -= 1
            self.win_aei -= 1
        elif (cpuchoice == "b1"):
            self.b = self.cpu
            self.play_choices.remove("b1")
            self.win_abc -= 1
            self.win_beh -= 1
        elif (cpuchoice == "c1"):
            self.c = self.cpu
            self.play_choices.remove("c1")
            self.win_abc -= 1
            self.win_ceg -= 1
            self.win_cfi -= 1
        elif (cpuchoice == "a2"):
            self.d = self.cpu
            self.play_choices.remove("a2")
            self.win_adg -= 1
            self.win_def -= 1
        elif (cpuchoice == "b2"):
            self.e = self.cpu
            self.play_choices.remove("b2")
            self.win_aei -= 1
            self.win_beh -= 1
            self.win_ceg -= 1
            self.win_def -= 1
        elif (cpuchoice == "c2"):
            self.f = self.cpu
            self.play_choices.remove("c2")
            self.win_cfi -= 1
            self.win_def -= 1
        elif (cpuchoice == "a3"):
            self.g = self.cpu
            self.play_choices.remove("a3")
            self.win_ghi -= 1
            self.win_adg -= 1
            self.win_ceg -= 1
        elif (cpuchoice == "b3"):
            self.h = self.cpu
            self.play_choices.remove("b3")
            self.win_ghi -= 1
            self.win_beh -= 1
        elif (cpuchoice == "c3"):
            self.i = self.cpu
            self.play_choices.remove("c3")
            self.win_aei -= 1
            self.win_cfi -= 1
            self.win_ghi -= 1

        self.board = "   a   b   c\n1  " + self.a + " | " + self.b + " | " + self.c + "\n2  " + self.d + " | " + self.e + " | " + self.f + "\n3  " + self.g + " | " + self.h + " | " + self.i

        if (self.win_abc == -3):
            self.cpu_win = True
        elif (self.win_def == -3):
            self.cpu_win = True
        elif (self.win_ghi == -3):
            self.cpu_win = True
        elif (self.win_adg == -3):
            self.cpu_win = True
        elif (self.win_beh == -3):
            self.cpu_win = True
        elif (self.win_cfi == -3):
            self.cpu_win = True
        elif (self.win_aei == -3):
            self.cpu_win = True
        elif (self.win_ceg == -3):
            self.cpu_win = True

        if (self.cpu_win == True):
            print(self.board)
            print("YOU LOSE")
            self.y_n_input()
        elif (self.play_choices == []):
            print("TIE")
            self.y_n_input()
        else:
            self.playerturn()
    
    def save_game(self):
        Xs = []
        Os = []
        if (self.a == "X"):
            Xs.append("a1")
        elif (self.a == "O"):
            Os.append("a1")
        if (self.b == "X"):
            Xs.append("b1")
        elif (self.b == "O"):
            Os.append("b1")
        if (self.c == "X"):
            Xs.append("c1")
        elif (self.c == "O"):
            Os.append("c1")
        if (self.d == "X"):
            Xs.append("a2")
        elif (self.d == "O"):
            Os.append("a2")
        if (self.e == "X"):
            Xs.append("b2")
        elif (self.e == "O"):
            Os.append("b2")
        if (self.f == "X"):
            Xs.append("c2")
        elif (self.f == "O"):
            Os.append("c2")
        if (self.g == "X"):
            Xs.append("a3")
        elif (self.g == "O"):
            Os.append("a3")
        if (self.h == "X"):
            Xs.append("b3")
        elif (self.h == "O"):
            Os.append("b3")
        if (self.i == "X"):
            Xs.append("c3")
        elif (self.i == "O"):
            Os.append("c3")
            
        with open((self.username + "x.txt"), "w") as saveexport:
            for str in Xs:
                saveexport.write(str + "\n")

        with open((self.username + "o.txt"), "w") as saveexport:
            for str in Os:
                saveexport.write(str + "\n")

        with open((self.username + "choices.txt"), "w") as saveexport:
            for str in self.play_choices:
                saveexport.write(str + "\n")

        sys.exit("GOODBYE")

    def y_n_input(self):
        self.play_choices = ["a1", "b1", "c1", "a2", "b2", "c2", "a3", "b3", "c3"]
        Xs = []
        Os = []
        with open((self.username + "x.txt"), "w") as saveexport:
            for str in Xs:
                saveexport.write(str + "\n")

        with open((self.username + "o.txt"), "w") as saveexport:
            for str in Os:
                saveexport.write(str + "\n")

        with open((self.username + "choices.txt"), "w") as saveexport:
            for str in self.play_choices:
                saveexport.write(str + "\n")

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