from cs1robots import * # type: ignore

load_world("worlds/hurdles1.wld") # type: ignore
hubo = Robot() # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  hubo.turn_left()
  hubo.turn_left()
  hubo.turn_left()

def pass_odd_hurdle():
  hubo.move()
  hubo.turn_left() #hubo facing north
  hubo.move()
  turn_right() #hubo facing east

def pass_even_hurdle():
  hubo.move()
  turn_right() #hubo facing south
  hubo.move()
  hubo.turn_left() #hubo facing east

def Hurdle():
  for i in range(4):
    pass_odd_hurdle()
    pass_even_hurdle()

  hubo.move()
  hubo.pick_beeper()

Hurdle()