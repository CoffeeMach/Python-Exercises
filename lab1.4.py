from cs1robots import * # type: ignore

load_world("worlds/harvest1.wld") # type: ignore
hubo = Robot() # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  hubo.turn_left()
  hubo.turn_left()
  hubo.turn_left()

def move_to_end():
  for k in range(5):
    hubo.pick_beeper()
    hubo.move()
  hubo.pick_beeper()  # pick the last beeper of the line

def move_forward():
  hubo.turn_left()
  move_to_end()
  turn_right()
  hubo.move()

def move_backward():
  turn_right()
  move_to_end()
  hubo.turn_left()
  hubo.move()

def Harvest1():
  hubo.move()
  for i in range(2):
    move_forward()
    move_backward()
  move_forward()
  turn_right()
  move_to_end()

Harvest1()