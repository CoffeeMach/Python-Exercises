# Return

from cs1robots import * # type: ignore

load_world("worlds/yardwork.wld") # type: ignore
hubo = Robot(orientation="W", avenue = 3, street = 5) # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  for i in range(3):
    hubo.turn_left()

def go_back_home():
  while hubo.get_pos() != (1, 1):
    if hubo.front_is_clear():
      hubo.move()
    else:
      hubo.turn_left()


hubo._beeper_bag

def search_world():
  if hubo.front_is_clear():
    hubo.move()
  elif (not hubo.front_is_clear() and not hubo.left_is_clear()):
    go_back_home()
  elif hubo._dir == 1: # facing east
    hubo.turn_left()
    if hubo.front_is_clear():
      hubo.move()
    hubo.turn_left()
  elif hubo._dir == 3: # facing west
    turn_right()
    if hubo.front_is_clear():
      hubo.move()
    turn_right()

hubo._beeper_bag
    

while True:
  search_world()
  if hubo.get_pos() == (1,1):
    while hubo._dir != 3:
      hubo.turn_left()
    break

  hubo.carr