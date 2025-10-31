#HiddenTask

from cs1graphics import Canvas
from cs1robots import * # type: ignore

create_world() # type: ignore
hubo = Robot(beepers = 15) # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  for i in range(3):
    hubo.turn_left()

def move_with_fuel():
  while hubo.carries_beepers():
    hubo.drop_beeper()
    if hubo.front_is_clear():
      hubo.move()
    else:
      exit()

  
while True:
  move_with_fuel()