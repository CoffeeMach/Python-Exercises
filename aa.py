import time
import random
from cs1graphics import *
from hidden import get_piece_image, create_boards, create_yut_sticks, throw_yut_sticks, add_turn_text, add_throw_button_and_wait, clear_yut_stick_board


class Piece:
    def __init__(self, piece_id, start_index):
        
        self.piece_id = piece_id
        self.start_index = start_index
        self.current_index = start_index

        
    def get_point_by_current_index(self):
    
        index_to_coordinates = {
            -4: (520, 350),
            -3: (480, 350),
            -2: (520, 250),
            -1: (480, 250),
            1: (350, 290),
            2: (350, 230),
            3: (350, 170),
            4: (350, 110),
            5: (350, 50),
            6: (290, 50),
            7: (230, 50),
            8: (170, 50),
            9: (110, 50),
            10: (50, 50),
            11: (50, 110),
            12: (50, 170),
            13: (50, 230),
            14: (50, 290),
            15: (50, 350),
            16: (110, 350),
            17: (170, 350),
            18: (230, 350),
            19: (290, 350),
            20: (350, 350),
            21: (300, 100),
            22: (250, 150),
            23: (200, 200),
            24: (150, 250),
            25: (100, 300),
            26: (100, 100),
            27: (150, 150),
            28: (200, 200),
            29: (250, 250),
            30: (300, 300),
        }

        return index_to_coordinates.get(self.current_index, (0, 0))


    def set_current_index(self, steps_to_move):

        if self.current_index == 5:
            self.current_index = 21 + steps_to_move - 1

        elif self.current_index == 10:
            self.current_index = 26 + steps_to_move - 1
            
        elif self.current_index == 20:
            self.current_index = 0
        
        elif self.current_index == 19 and steps_to_move > 1:
            self.current_index = 0

        elif self.current_index == 18 and steps_to_move > 2:
            self.current_index = 0

        elif self.current_index == 17 and steps_to_move > 3:
            self.current_index = 0

        elif self.current_index == 16 and steps_to_move > 4:
            self.current_index = 0

        elif self.current_index == 15 and steps_to_move > 5:
            self.current_index = 0

        elif self.current_index < 0:
            self.current_index = steps_to_move

        elif self.current_index == 21:
            if steps_to_move == 5:
                self.current_index = 15
            else:
                self.current_index += steps_to_move

        elif self.current_index == 22:
            if steps_to_move == 4:
                self.current_index = 15
            elif steps_to_move == 5:
                self.current_index = 16
            else:
                self.current_index += steps_to_move

        elif self.current_index == 23:
            if steps_to_move == 4 or steps_to_move == 5:
                self.current_index = 0
            elif steps_to_move == 3:
                self.current_index = 20
            else:
                self.current_index = 28 + steps_to_move

        elif self.current_index == 24:
            if steps_to_move == 1:
                self.current_index = 25
            elif steps_to_move > 1:
                self.current_index = 15 + steps_to_move - 2

        elif self.current_index == 25:
            self.current_index = 15 + steps_to_move - 1

        elif self.current_index == 26:
            if steps_to_move == 5:
                self.current_index = 20
            else:
                self.current_index += steps_to_move

        elif self.current_index == 27:
            if steps_to_move == 4:
                self.current_index = 20
            elif steps_to_move == 5:
                self.current_index = 0
            else:
                self.current_index += steps_to_move

        elif self.current_index == 28:
            if steps_to_move > 3:
                self.current_index = 0
            elif steps_to_move == 3:
                self.current_index = 20
            else:
                self.current_index += steps_to_move

        elif self.current_index == 29:
            if steps_to_move > 2:
                self.current_index = 0
            elif steps_to_move == 2:
                self.current_index = 20
            else:
                self.current_index += steps_to_move

        elif self.current_index == 30:
            if steps_to_move > 1:
                self.current_index = 0
            elif steps_to_move == 1:
                self.current_index = 20

        else:
            self.current_index += steps_to_move


class Player:
    def __init__(self, player_id, start_index):
        self.player_id = player_id
        self.piece = Piece(piece_id=0, start_index=start_index)
    
    def move_piece_by_yut_sticks(self, yut_sticks):
        
        steps_to_move = yut_sticks.count("unmarked")

        if steps_to_move == 0:
            steps_to_move = 5

        self.piece.set_current_index(steps_to_move)
        

    def is_winner(self):
        
        return self.piece.current_index == 0
        

def create_piece_images(canvas):
    piece_images = Layer()
    canvas.add(piece_images)
    return piece_images


def update_piece_images(piece_images, players):
    piece_images.clear()
    for player in players:
        if getattr(player.piece, "current_index", 0) == 0:
            continue
        piece_image = get_piece_image(player.player_id)
        x, y = player.piece.get_point_by_current_index()
        piece_image.moveTo(x, y)
        piece_images.add(piece_image)


def print_winner(player, yut_stick_board):
    winner_text = Text(f"Player {player.player_id} Win!")
    winner_text.setFontColor("white")
    winner_text.moveTo(0, -50)
    yut_stick_board.add(winner_text)
    

def expected_results():
    """ You can modify this function. """
    def print_attr(obj, attr):
        if hasattr(obj, attr):
            print(f"{attr}: {getattr(obj, attr)}")
            
    print("### Task 1.1 ###")
    piece = Piece(piece_id=0, start_index=-1)
    print_attr(piece, "piece_id")
    print_attr(piece, "start_index")
    print_attr(piece, "current_index")
    
    print("\n### Task 1.2 ###")
    piece.current_index = 15
    x, y = piece.get_point_by_current_index()
    print(f"Coordinates of the piece: {(x, y)}")
    
    print("\n### Task 1.3 ###")
    piece.set_current_index(steps_to_move=5)
    print_attr(piece, "current_index")
    
    print("\n### Task 1.4 ###")
    player = Player(player_id=0, start_index=-1)
    gae = ["marked", "unmarked", "marked", "unmarked"]
    player.move_piece_by_yut_sticks(yut_sticks=gae)
    print_attr(player.piece, "current_index")
    
    print("\n### Task 1.5 ###")
    player.piece.current_index = 20
    is_winner = player.is_winner()
    print(f"Is Player {player.player_id} the winner?: {is_winner}")

    do = ["marked", "unmarked", "marked", "marked"]
    player.move_piece_by_yut_sticks(yut_sticks=do)
    is_winner = player.is_winner()
    print(f"Is Player {player.player_id} the winner?: {is_winner}")

    
    

def play():
    """ Do not modify this function. """
    canvas = Canvas(600, 400, "grey", "Mini Yutnori")
    yut_stick_board = create_boards(canvas)
    yut_sticks = create_yut_sticks(yut_stick_board)
    
    start_index = random.randint(-4, -1)
    player = Player(player_id=0, start_index=start_index)
    piece_images = create_piece_images(canvas)
    update_piece_images(piece_images, [player])
    
    while True:
        turn_text = add_turn_text(player, yut_stick_board)
        throw_button = add_throw_button_and_wait(yut_stick_board)
        throw_yut_sticks(yut_sticks)
        
        moved = False
        while not moved:
            cue = canvas.wait() # wait indefinitely for user event
            click = cue.getMouseLocation()
            if 470 < click.getX() < 530 and 150 < click.getY() < 180:
                throw_yut_sticks(yut_sticks)
                continue
            if getattr(player.piece, "current_index", 0) == 0:
                continue
            if not isinstance(getattr(player.piece, "piece_id", None), int):
                continue
            x, y = player.piece.get_point_by_current_index()
            if click.distance(Point(x, y)) < 15:
                player.move_piece_by_yut_sticks([stick.face for stick in yut_sticks])
                moved = True
                
        if player.is_winner():
            break
        
        update_piece_images(piece_images, [player])
        clear_yut_stick_board(yut_stick_board, turn_text, throw_button)
    
    update_piece_images(piece_images, [player])
    clear_yut_stick_board(yut_stick_board, turn_text, throw_button)
    print_winner(player, yut_stick_board)



if __name__ == "__main__":
    expected_results()
    play()