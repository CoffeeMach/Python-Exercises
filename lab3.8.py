#Plant2

from cs1graphics import Canvas
from cs1robots import * # type: ignore

load_world("worlds/neww.wld") # type: ignore
hubo = Robot(beepers = 0) # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  for i in range(3):
    hubo.turn_left()

def encounter_first_wall():
  if hubo._dir != 1 and hubo.facing_north():
    return True

def find_first_wall():
  if hubo.front_is_clear():
    hubo.move()
  else:
    hubo.turn_left()


def search_world():
  if hubo._beeper_bag == 1:
    hubo.drop_beeper()
    exit()
  elif not hubo.on_beeper() and hubo.front_is_clear() and hubo.carries_beepers():
    hubo.drop_beeper()
  elif hubo._dir == 3: # facing east
    if hubo.carries_beepers():
      hubo.drop_beeper()
      hubo.turn_left()
    if hubo.front_is_clear() and hubo.carries_beepers():
      hubo.move()
    if hubo.carries_beepers():
      hubo.drop_beeper()
      hubo.turn_left()
  elif hubo._dir == 1: # facing west
    if hubo.carries_beepers():
      hubo.drop_beeper()
      turn_right()
    if hubo.front_is_clear() and hubo.carries_beepers():
      hubo.move()
    if hubo.carries_beepers():
      hubo.drop_beeper()
      turn_right()


while True:
  while hubo.on_beeper() and hubo.get_pos() == (1, 1):
    hubo.pick_beeper()

  

  if encounter_first_wall():
    hubo.move()
    hubo.turn_left()

  search_world()
    