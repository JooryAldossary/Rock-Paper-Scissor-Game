# Title: Rock Paper Scissor Game
# Description: A simple rock paper and scissors game between the player and computer which counts each win, and displays the winner who reach 5 wins first.


# Import library
import tkinter as tk
import random
from tkinter import messagebox

# Main window
window = tk.Tk()
window.geometry("300x300")
window.title("Rock Paper Scissor Game")
window['background'] = "linen"

# Computer values
computer_value = {0: "Rock", 1: "Paper", 2: "Scissor"}

# Player wins
player_wins = 0

# Computer wins count
computer_wins = 0


# Update the player wins count
def update_player_wins():
    player_wins_label.config(text="Player Wins: " + str(player_wins))
    if player_wins == 5 and player_wins > computer_wins:
        messagebox.showinfo("Game Over", "Player wins the game!")
        reset_game()


# Update the computer wins count
def update_computer_wins():
    computer_wins_label.config(text="Computer Wins: " + str(computer_wins))
    if computer_wins == 5 and player_wins < computer_wins:
        messagebox.showinfo("Game Over", "Computer wins the game!")
        reset_game()


# Reset the game
def reset_game():
    global computer_wins
    global player_wins
    computer_wins = 0
    player_wins = 0
    l1.config(text="Player")
    l3.config(text="Computer")
    l4.config(text="")
    update_computer_wins()
    update_player_wins()


# If player selected rock
def isrock():
    global player_wins
    global computer_wins
    x = computer_value[random.randint(0, 2)]
    if x == "Rock":
        match_result = "Match Draw"
    elif x == "Scissor":
        match_result = "Player Win"
        player_wins = player_wins + 1
    else:
        match_result = "Computer Win"
        computer_wins = computer_wins + 1
    l4.config(text=match_result)
    l1.config(text="Rock")
    l3.config(text=x)
    update_player_wins()
    update_computer_wins()


# If player selected paper
def ispaper():
    global player_wins
    global computer_wins
    x = computer_value[random.randint(0, 2)]
    if x == "Paper":
        match_result = "Match Draw"
    elif x == "Scissor":
        match_result = "Computer Win"
        computer_wins = computer_wins + 1
    else:
        match_result = "Player Win"
        player_wins = player_wins + 1
    l4.config(text=match_result)
    l1.config(text="Paper")
    l3.config(text=x)
    update_player_wins()
    update_computer_wins()


# If player selected scissor
def isscissor():
    global player_wins
    global computer_wins
    x = computer_value[random.randint(0, 2)]
    if x == "Rock":
        match_result = "Computer Win"
        computer_wins = computer_wins + 1
    elif x == "Scissor":
        match_result = "Match Draw"
    else:
        match_result = "Player Win"
        player_wins = player_wins + 1
    l4.config(text=match_result)
    l1.config(text="Scissor")
    l3.config(text=x)
    update_player_wins()
    update_computer_wins()


# Developers window
class Developer:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def printInfo(self):
        return f"Name: {self.name}\nID: {self.id}"


def developers():
    w = tk.Tk()
    w.geometry("300x300")
    w.title("Developers")
    developers_list = [
        Developer("Joory aldossary", 2230007045),
        Developer("Kholod alattas", 2230002818),
        Developer("Ruaa alghamdi", 2230004331),
        Developer("Sara alotaybi", 2230004623),
        Developer("Lujain alhmoud", 2230001895)
    ]
    t = tk.Text(w)
    for dev in developers_list:
        t.insert("15.14", dev.printInfo())
        t.insert("15.14", "\n\n")
    t.pack()


# The title of the game
Label1 = tk.Label(window, text="Rock Paper Scissor", font="normal 20 bold", fg="darkslategray")
Label1.pack(side='top')
Label1['background'] = "linen"

# The reset button
Button1 = tk.Button(window, text="Reset Game", font=10, fg="violetred4", bg="ivory4", command=reset_game)
Button1.pack(side='bottom')

# The (player vs computer)/(rock vs paper) labels
frame1 = tk.Frame(window)
frame1.pack()

l1 = tk.Label(frame1, text="Player", font=10, fg='darkorchid4', bg="linen")
l1.pack(side='left')

l2 = tk.Label(frame1, text="VS", font=10.5, fg='firebrick', bg="linen")
l2.pack(side='left')

l3 = tk.Label(frame1, text="Computer", font=10, fg='RoyalBlue', bg="linen")
l3.pack()

# The (rock paper scissor) buttons
frame2 = tk.Frame(window)
frame2.pack()

RB = tk.Button(frame2, text="Rock", font=10, width=7, command=isrock, fg='peachpuff4')
RB.pack(side='left')

PB = tk.Button(frame2, text="Paper", font=10, width=7, command=ispaper, fg='peachpuff4')
PB.pack(side='left')

SB = tk.Button(frame2, text="Scissor", font=10, width=7, command=isscissor, fg='peachpuff4')
SB.pack(side='left')

# Developers button
d = tk.Button(text="Developers", font=10, width=11, fg="slateblue4", command=developers, bg='snow3')
d.pack(side='bottom')

# The winner label
l5 = tk.Label(window, text="The winner is who reach 5 first", font=10, fg="palegreen4", bg='khaki1')
l5.pack(side='bottom')

# Player wins count label
player_wins_label = tk.Label(window, text="Player Wins: 0", font=10, fg="darkorchid4")
player_wins_label.pack(side='bottom')
player_wins_label['background'] = "linen"

# Computer wins count label
computer_wins_label = tk.Label(window, text="Computer Wins: 0", font=10, fg="RoyalBlue")
computer_wins_label.pack(side='bottom')
computer_wins_label['background'] = "linen"

# The label where the score will appear
l4 = tk.Label(window, text="", font=20, bg="white", width=19, fg='forestgreen')
l4.pack()

window.mainloop()
