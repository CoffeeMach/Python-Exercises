from cs1graphics import *
from hidden import get_piece_image, create_boards, create_yut_sticks, throw_yut_sticks, add_turn_text, add_throw_button_and_wait, clear_yut_stick_board


class Piece:
    def __init__(self, piece_id, start_index):
    
        self.piece_id = piece_id
        self.start_index = start_index
        self.current_index = start_index
        self.piggyback = False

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
    def __init__(self, player_id):
        self.player_id = player_id
        self.pieces = [
            Piece(piece_id=0, start_index=-2*player_id-1),
            Piece(piece_id=1, start_index=-2*player_id-2)
        ]
    
    def move_piece_by_yut_sticks(self, piece_id, yut_sticks):
        """
        Task 2.2.
            (1) Calculate the number of steps to move using `yut_sticks`.
            (2) Update a piece of the player corresponding to `piece_id` using `set_current_index`.
            (3) If the two pieces of the player land at the same point, set their 'piggyback' attributes to `True`.
        
        Input:
            piece_id (int): id of the piece to be moved
            yut_sticks (list of str): list of 4 strings each of which is either "marked" or "unmarked".
        Output:
            None
        """
        steps_to_move = yut_sticks.count("unmarked")

        if steps_to_move == 0:
            steps_to_move = 5

        self.pieces[piece_id].set_current_index(steps_to_move)

        if self.pieces[Piece]].current_index == self.pieces[Piece(piece_id=1, start_index=-2*self.player_id-2)].current_index:
            self.pieces[Piece(piece_id=0, start_index=-2*self.player_id-1)].piggyback = True
            self.pieces[Piece(piece_id=1, start_index=-2*self.player_id-2)].piggyback = True

    
    def is_winner(self):
        """
        Task 2.3.
            Determine whether the player is currently the winner.
            A player is the winner if every piece of the player currently completes a full round on the Yut board.
        
        Output
            is_player_winner (bool): whether the player is the current winner
        """
        ##### Implement Here #####
        return False
        ##########################


def capture_and_get_next_players(current_player, current_opponent):
    """
    Task 2.4.
        (1) If one of the current player's pieces captures the opponent's pieces,
            update the captured pieces' attributes to set their `piggyback` attributes to `False`,
            and return them to their starting position.
        (2) This function should return a tuple of two Player objects:
            the next player and their opponent for the upcoming turn.
            If any pieces were captured, the turn remains the same.
    
    Input
        current_player (Player): current player's object
        opponent_player (Player): the other player's object
    
    Output
        next_player, next_opponent (tuple of Player): the next player and its opponent player for the next iteration
    """
    ##### Implement Here #####
    return current_player, current_opponent
    ##########################


def create_piece_images(canvas):
    piece_images = Layer()
    canvas.add(piece_images)
    return piece_images


def update_piece_images(piece_images, players):
    piece_images.clear()
    for player in players:
        for piece in player.pieces:
            if getattr(piece, "current_index", 0) == 0:
                continue
            if not isinstance(getattr(piece, "piggyback", None), bool):
                continue
            piece_image = get_piece_image(player.player_id, piece.piggyback)
            x, y = piece.get_point_by_current_index()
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
            
    print("### Task 2.1 ###")
    piece = Piece(piece_id=0, start_index=-1)
    print_attr(piece, "piece_id")
    print_attr(piece, "start_index")
    print_attr(piece, "current_index")
    print_attr(piece, "piggyback")
    
    print("\n### Task 2.2 ###")
    player = Player(player_id=0)
    player.pieces[0].current_index = -1
    player.pieces[1].current_index = 2
    gae = ["marked", "unmarked", "marked", "unmarked"]
    player.move_piece_by_yut_sticks(piece_id=0, yut_sticks=gae)
    print_attr(player.pieces[0], "current_index")
    print_attr(player.pieces[0], "piggyback")
    print_attr(player.pieces[1], "piggyback")
    
    print("\n### Task 2.3 ###")
    player = Player(player_id=0)
    player.pieces[0].current_index = 0
    player.pieces[1].current_index = 20
    is_winner = player.is_winner()
    print(f"Is Player {player.player_id} the winner?: {is_winner}")
    do = ["marked", "unmarked", "marked", "marked"]
    player.move_piece_by_yut_sticks(piece_id=1, yut_sticks=do)
    is_winner = player.is_winner()
    print(f"Is Player {player.player_id} the winner?: {is_winner}")
    
    print("\n### Task 2.4 ###")
    player = Player(player_id=0)
    opponent = Player(player_id=1)
    player.pieces[0].current_index = 0
    player.pieces[1].current_index = 2
    opponent.pieces[0].current_index = 0
    opponent.pieces[1].current_index = 4
    
    gae = ["marked", "unmarked", "marked", "unmarked"]
    player.move_piece_by_yut_sticks(piece_id=1, yut_sticks=gae)
    next_player, next_opponent = capture_and_get_next_players(player, opponent)
    print(f"Captured piece goes to index {opponent.pieces[1].current_index}.")
    print(f"Next player is Player {next_player.player_id}.")
    print(f"Next opponent is Player {next_opponent.player_id}.")
    

def play():
    """ Do not modify this function. """
    canvas = Canvas(600, 400, "grey", "Mini Yutnori")
    yut_stick_board = create_boards(canvas)
    yut_sticks = create_yut_sticks(yut_stick_board)
    
    player, opponent = Player(player_id=0), Player(player_id=1)
    piece_images = create_piece_images(canvas)
    update_piece_images(piece_images, [player, opponent])
    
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
            for piece in player.pieces:
                if getattr(piece, "current_index", 0) == 0:
                    continue
                if not isinstance(getattr(piece, "piece_id", None), int):
                    continue
                x, y = piece.get_point_by_current_index()
                if click.distance(Point(x, y)) < 15:
                    player.move_piece_by_yut_sticks(piece.piece_id, [stick.face for stick in yut_sticks])
                    moved = True
                
        if player.is_winner():
            break
        
        player, opponent = capture_and_get_next_players(player, opponent)
        update_piece_images(piece_images, [player, opponent])
        clear_yut_stick_board(yut_stick_board, turn_text, throw_button)
    
    update_piece_images(piece_images, [player, opponent])
    clear_yut_stick_board(yut_stick_board, turn_text, throw_button)
    print_winner(player, yut_stick_board)


if __name__ == "__main__":
    expected_results()
    play()
