from cs1robots import * # type: ignore

create_world() # type: ignore
hubo = Robot() # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  hubo.turn_left()
  hubo.turn_left()
  hubo.turn_left()

def turn_around():
  hubo.turn_left()
  hubo.turn_left()

def step_back():
    turn_around()
    hubo.move()
    turn_around()

def move_to_end():
  for k in range(9):
    hubo.move()
  

"""for k in range(4):
  hubo.set_pause(0.5)
  hubo.move()
  hubo.move()
  hubo.turn_left()"""

"""hubo.turn_left()
for k in range(4):
  hubo.set_pause(0.5)
  hubo.move()
  turn_right()"""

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

def make_zigzag():
  for i in range(4):
    move_forward()
    move_backward()
  move_forward()
  turn_right()
  move_to_end()
  hubo.turn_left()

make_zigzag()