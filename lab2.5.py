from cs1robots import * # type: ignore

load_world("worlds/hurdles3.wld") # type: ignore
hubo = Robot(beepers = 36) # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  for i in range(3):
    hubo.turn_left()

def jump_one_hurdle():
  hubo.turn_left()
  hubo.move()
  turn_right()
  hubo.move()
  turn_right()
  hubo.move()
  hubo.turn_left()

def move_jump_or_finish():
  # test for end of race
  if not hubo.on_beeper():
    # is there a hurdle?
    if hubo.front_is_clear():
      hubo.move()
    else:
      jump_one_hurdle()

while not hubo.on_beeper():
  move_jump_or_finish()