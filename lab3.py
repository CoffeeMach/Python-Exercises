from cs1robots import * # type: ignore

load_world("worlds/maze1.wld") # type: ignore
hubo = Robot(beepers = 1) # type: ignore
hubo.set_trace("purple") # type: ignore

def turn_right():
  for i in range(3):
    hubo.turn_left()

def mark_start():
  while not hubo.front_is_clear():
    hubo.turn_left()
  hubo.move()

def follow_right_wall():
  if hubo.right_is_clear():
    turn_right()
    hubo.move()
  elif hubo.front_is_clear():
    hubo.move()
  else:
    hubo.turn_left()

mark_start()

while not hubo.on_beeper():
  follow_right_wall()