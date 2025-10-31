from cs1robots import * # type: ignore

load_world("worlds/newspaper.wld") # type: ignore
hubo = Robot(beepers=1) # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  hubo.turn_left()
  hubo.turn_left()
  hubo.turn_left()

def turn_around():
  hubo.turn_left()
  hubo.turn_left()

def go_up_one_stair():
  hubo.move()
  hubo.turn_left()
  hubo.move()
  turn_right()
  hubo.move()

def go_down_one_stair():
  hubo.move()
  hubo.move()
  hubo.turn_left()
  hubo.move()
  turn_right()

def go_up():
  for i in range(4):
    go_up_one_stair()
  hubo.move()
  hubo.drop_beeper()

def go_down():
  for i in range(4):
    go_down_one_stair()
  hubo.move()

def Newspaper_Delivery():
  go_up()
  turn_around()
  go_down()

Newspaper_Delivery()