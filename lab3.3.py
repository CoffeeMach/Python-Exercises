#Trash1

from cs1robots import * # type: ignore

load_world("worlds/trash2.wld") # type: ignore
hubo = Robot(beepers = 0) # type: ignore
hubo.set_trace("red") # type: ignore

counter = 0

def turn_right():
  for i in range(3):
    hubo.turn_left()

def collect_beepers():
  if hubo.on_beeper():
    hubo.pick_beeper()
  elif hubo.front_is_clear():
    hubo.move()
  else:
    turn_right()

def hubo_move():
  if hubo.front_is_clear():
    hubo.move()
  else:
    hubo.turn_left()

hubo.move()

while True:
  if hubo.get_pos() == (1,1):
    counter += 1
    if counter == 3:
      hubo.turn_left()
      break
  if hubo.get_pos() == (1,2):
    while hubo.carries_beepers():
      hubo.drop_beeper()
    hubo_move()
  else:
    collect_beepers()