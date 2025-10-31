from cs1robots import * # type: ignore

load_world("worlds/harvest2.wld") # type: ignore
hubo = Robot() # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  for i in range(3):
    hubo.turn_left()

def turn_around():
  hubo.turn_left()
  hubo.turn_left()

for i in range(5):
    hubo.move()

hubo.turn_left()
hubo.move()
hubo.pick_beeper()

def repetition():
  hubo.move()
  hubo.turn_left()
  hubo.move()
  hubo.pick_beeper()



for i in range(5):
  repetition()
  turn_right()

for i in range(5):
  turn_right()
  repetition()

turn_around()

for i in range(5):
  repetition()
  turn_right()

turn_right()

for i in range(4):
  repetition()
  turn_right()

for i in range(4):
  turn_right()
  repetition()

turn_around()

for i in range(3):
  repetition()
  turn_right()

turn_right()

for i in range(3):
  repetition()
  turn_right()

for i in range(2):
  turn_right()
  repetition()

turn_around()

for i in range(2):
  repetition()
  turn_right()

turn_right()

for i in range(1):
  repetition()
  turn_right()

for i in range(1):
  turn_right()
  repetition()