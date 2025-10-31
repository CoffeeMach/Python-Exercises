from cs1robots import * # type: ignore

load_world("worlds/harvest2.wld") # type: ignore
hubo = Robot() # type: ignore
hubo.set_trace("red") # type: ignore

def move_to_end():
  for k in range(11):
    if hubo.on_beeper():
      hubo.pick_beeper()
    hubo.move()

def turn_right():
  for i in range(3):
    hubo.turn_left()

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

def Harvest_Again():
  for i in range(5):
    move_forward()
    move_backward()
  move_forward()
  turn_right()
  move_to_end()
  hubo.turn_left()

Harvest_Again()