# Trash3

from cs1robots import * # type: ignore

load_world("worlds/trash3.wld") # type: ignore

hubo = Robot("blue") # type: ignore
hubo.set_trace("blue") # type: ignore

ami = Robot("green") # type: ignore
ami.set_trace("green") # type: ignore

def turn_right(robot):
  for i in range(3):
    robot.turn_left()

def go_back_home(robot):
  while robot.get_pos() != (1, 1):
    if robot.front_is_clear():
      robot.move()
    else:
      robot.turn_left()

def search_world_hubo(hubo):
  if hubo.on_beeper():
    hubo.pick_beeper()
    print("ami beeper count: ", ami._beeper_bag)
  elif hubo.front_is_clear():
    hubo.move()
  elif (not hubo.front_is_clear() and not hubo.left_is_clear()):
    go_back_home(hubo)
  else:
    if hubo._dir == 3:
      hubo.turn_left()
      if hubo.front_is_clear():
        hubo.move()
      hubo.turn_left()
    elif hubo._dir == 1: # facing west or north
      turn_right(hubo)
      if hubo.front_is_clear():
        hubo.move()
      turn_right(hubo)

def search_world_ami(ami):
  if ami.on_beeper():
    ami.pick_beeper()
    print("hubo beeper count: ", hubo._beeper_bag)
  elif ami.front_is_clear():
    ami.move()
  elif (not ami.front_is_clear() and not ami.left_is_clear()):
    go_back_home(ami)
  elif ami._dir == 2: # facing south
    ami.turn_left()
    if ami.front_is_clear():
      ami.move()
    ami.turn_left()
  elif ami._dir == 0: # facing north
    turn_right(ami)
    if ami.front_is_clear():
      ami.move()
    turn_right(ami)

hubo.move()

ami.turn_left()
ami.move()

while True:
  search_world_hubo(hubo)
  search_world_ami(ami)

  if hubo.get_pos() == (1,1) and ami.get_pos() == (1,1):
    if hubo.carries_beepers():
      while hubo.carries_beepers():
        hubo.drop_beeper()
    if ami.carries_beepers():
      while ami.carries_beepers():
        ami.drop_beeper()
    break  # Exit once both robots are home and beepers are dropped