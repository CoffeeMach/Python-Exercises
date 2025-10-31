from cs1robots import *


def try_move(hubo):
    def turn_around():
        for i in range (2):
            hubo.turn_left()

    if not hubo.front_is_clear():
        return False
    elif hubo.front_is_clear():
        hubo.move()
        if hubo.on_beeper():
            while hubo.on_beeper():
                hubo.pick_beeper()

            # case1 where hubo is on home
            if hubo._beeper_bag == 1:
                hubo.drop_beeper()
                return True
            
            # case2 where hubo is on block
            elif hubo._beeper_bag == 2:
                if hubo.front_is_clear() and not hubo.on_beeper():
                    hubo.move()
                    hubo.drop_beeper()
                    hubo.drop_beeper()
                    turn_around()
                    hubo.move()
                    turn_around()
                    return True
                elif hubo.on_beeper():
                    while hubo.on_beeper():
                        hubo.pick_beeper()
                    if hubo._beeper_bag == 3:
                        hubo.drop_beeper()
                        hubo.drop_beeper()
                        hubo.drop_beeper()
                        turn_around()
                        hubo.move()
                        turn_around()
                        return True
                    elif hubo._beeper_bag == 4:
                        hubo.drop_beeper()
                        hubo.drop_beeper()
                        turn_around()
                        hubo.move()
                        hubo.drop_beeper()
                        hubo.drop_beeper()
                        hubo.move()
                        turn_around()
                        return False
                    elif hubo._beeper_bag == 5:
                        hubo.drop_beeper()
                        hubo.drop_beeper()
                        hubo.drop_beeper()
                        turn_around()
                        hubo.move()
                        hubo.drop_beeper()
                        hubo.drop_beeper()
                        hubo.move()
                        turn_around()
                        return False
                else:
                    hubo.drop_beeper()
                    hubo.drop_beeper()
                    turn_around()
                    hubo.move()
                    turn_around()
                    return False

            # case3 where hubo is on block with a home
            elif hubo._beeper_bag == 3:
                if hubo.front_is_clear():
                    if hubo.on_beeper():
                        while hubo.on_beeper():
                            hubo.pick_beeper()
                        if hubo._beeper_bag == 4:
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            turn_around()
                            hubo.move()
                            hubo.drop_beeper()
                            turn_around()
                            return True
                        elif hubo._beeper_bag == 5:
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            turn_around()
                            hubo.move()
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            hubo.move()
                            turn_around()
                            return False
                        elif hubo._beeper_bag == 6:
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            turn_around()
                            hubo.move()
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            hubo.drop_beeper()
                            hubo.move()
                            turn_around()
                            return False
                    else:
                        hubo.drop_beeper()
                        hubo.move()
                        hubo.drop_beeper()
                        hubo.drop_beeper()
                        turn_around()
                        hubo.move()
                        turn_around()
                        return True
                else:
                    hubo.drop_beeper()
                    hubo.drop_beeper()
                    hubo.drop_beeper()
                    turn_around()
                    hubo.move()
                    turn_around()
                    return False
        
        return True

hubo.carr


def go_north(hubo):
    while True:
        if not hubo._dir == 0:
            hubo.turn_left()
        
        else:
            return try_move(hubo)
        
    
    
def go_west(hubo):
    while True:
        if not hubo._dir == 1:
            hubo.turn_left()
        
        else:
            return try_move(hubo)
        


def go_south(hubo):
    while True:
        if not hubo._dir == 2:
            hubo.turn_left()
        
        else:
            return try_move(hubo)
        


def go_east(hubo):
    while True:
        if not hubo._dir == 3:
            hubo.turn_left()
        
        else:
            return try_move(hubo)
        
    


def hubo_actions(hubo):
    counter = 0

    while True:
        keyHandler = input("Move (w,a,s,d) or exit(x)? ")
    
        if keyHandler == 'w':
            if go_north(hubo):
                counter += 1
        elif keyHandler == 'a':
            if go_west(hubo):
                counter += 1
        elif keyHandler == 's':
            if go_south(hubo):
                counter += 1
        elif keyHandler == 'd':
            if go_east(hubo):
                counter += 1
        elif keyHandler == 'x':
            return counter
        else:
            print("Invalid syntax. Try again.","\n")



if __name__ == "__main__":
    load_world('harvest3.wld')
    hubo = Robot()
    print("Total movements : ", hubo_actions(hubo))
