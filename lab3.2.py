#Task Rain2

from cs1robots import * # type: ignore

load_world("worlds/rain2.wld") # type: ignore
hubo = Robot(orientation="E", avenue= 2, street = 6, beepers = 15) # type: ignore
hubo.set_trace("red") # type: ignore

def turn_right():
  for i in range(3):
    hubo.turn_left()

def follow_left_wall():
  if hubo.get_pos() == (9,4):
    hubo.turn_left()
    hubo.move()
  elif hubo.left_is_clear():
    hubo.drop_beeper()
    hubo.move()
  elif hubo.front_is_clear():
    hubo.move()
  else:
    turn_right()

#initial move to start
hubo.move()
hubo.turn_left()
end_pos = hubo.get_pos()
hubo.move()

#hubo closes windows
while True:
  if hubo.get_pos() == end_pos:
    hubo.turn_left()
    break
  else:
    follow_left_wall()