#Task Return

from cs1robots import * # type: ignore

create_world() # type: ignore
hubo = Robot(orientation="E", avenue= 2, street = 6) # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  for i in range(3):
    hubo.turn_left()

def find_wall():
  if hubo.front_is_clear():
    hubo.move()
  else:
    hubo.turn_left()

while True:
  find_wall()
  if hubo.get_pos() == (1,1):
    while hubo._dir != 3:
      hubo.turn_left()
    break