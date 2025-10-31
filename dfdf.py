from cs1graphics import *
import time
import random

canvas = Canvas(640, 580)
canvas.setTitle("Memento")

path = "./images/"
names = ("Cho\'Gath.png", "Ahri.png", "Jinx.png", 
         "Lulu.png", "Nidalee.png", "Teemo.png")
cards = []
num_pads = []
tries = 0
correct_list = []

class Card(object):
    """A Memento card."""
    pass

def initialize(cards):
    # initialize cards
    for i in range(6):
        for k in range(4):
            img = Image(path+names[i])
            temp_tuple = (img, names[i])
            cards.append(temp_tuple)

    for i in range(24):
        card = Layer()
        rect = Rectangle(90, 120, Point(0, 0))
        text = Text(str(i), 18, Point(0, 0))
        card.add(rect)
        card.add(text)
        num_pads.append(card)

    random.shuffle(cards)

card1 = Card()


def print_cards():
    canvas.clear()
    w = 0
    h = 0
    i_w = 70
    i_h = 90
    for i in range(len(num_pads)):
        ################################################################
        if i in correct_list:   
        ################################################################
            cards[i][0].moveTo(i_w + w, i_h+h)
            canvas.add(cards[i][0])
        else:
            num_pads[i].moveTo(i_w + w, i_h+h)
            canvas.add(num_pads[i])

        w += 100
        if w % 600 == 0:
            w = 0
            h += 130
    time.sleep(1)


def is_valid(num1, num2):

    if num1 in correct_list or num2 in correct_list:
        return False

    if num1 == num2:
        return False

    if num1 < 0 or num1 >= len(cards) or num2 < 0 or num2 >= len(cards):
        return False

    return True


def check(num1, num2):
    canvas.add(cards[num1][0])

    canvas.add(cards[num2][0])
    time.sleep(1)

    if cards[num1][1] == cards[num2][1]:
        correct_list.append(num1)
        correct_list.append(num2)
        return True

    # If not a match, remove them after a short delay
    time.sleep(1)  
    print_cards()  
    return False

initialize(cards)
for i in range(24):
    correct_list.append(i)
print_cards()
time.sleep(3)
correct_list = []
print_cards()
print("### Welcome to the Python Memento game!!! ###")
###############################################################################
while True: # 3-2-2. Rewrite the condition for termination
###############################################################################
    if len(correct_list) == len(cards):
        print("Game Over! You found all pairs!")
        break
    ###########################################################################
    # 3-2-3. Print the number of tries and the corrected pairs
    if 10 <= (tries+1) % 100 <= 20:
        suffix = 'th'
    else:
        suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get((tries+1) % 10, 'th')

    print(str(tries+1) + suffix + " try. You got " + str(len(correct_list)//2) + " pairs.")
    ###########################################################################
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    if not is_valid(num1, num2):
        print("Invalid selection, please try again.")
        continue

    if check(num1, num2):
        print("Correct!")
    else:
        print("Wrong!")
    ###########################################################################
    # 3-2-4. Update number of tries (global variable, tries)
    tries += 1
    ###########################################################################
