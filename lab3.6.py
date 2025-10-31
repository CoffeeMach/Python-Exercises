# Trash3

from cs1robots import * # type: ignore

load_world("worlds/yardwork.wld") # type: ignore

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

def search_world(robot):
  if robot.on_beeper():
    robot.pick_beeper()
    print("hubo beeper count: ", hubo._beeper_bag)
    print("ami beeper count: ", ami._beeper_bag)
  elif robot.front_is_clear():
    robot.move()
  elif (not robot.front_is_clear() and not robot.left_is_clear()):
    go_back_home(robot)
  else:
    if robot._dir == 3:
      robot.turn_left()
      if robot.front_is_clear():
        robot.move()
      robot.turn_left()
    elif hubo._dir == 1: # facing west or north
      turn_right(robot)
      if robot.front_is_clear():
        robot.move()
      turn_right(robot)

hubo.move()

ami.turn_left()
ami.move()
turn_right(ami)

while True:
  search_world(hubo)
  search_world(ami)

  if hubo.get_pos() == (1,1) and ami.get_pos() == (1,1):
    if hubo.carries_beepers():
      while hubo.carries_beepers():
        hubo.drop_beeper()
    if ami.carries_beepers():
      while ami.carries_beepers():
        ami.drop_beeper()
    break  # Exit once both robots are home and beepers are dropped