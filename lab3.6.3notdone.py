# Trash3

from cs1robots import * # type: ignore

load_world("worlds/yardwork.wld") # type: ignore

hubo = Robot("blue") # type: ignore
hubo.set_trace("blue") # type: ignore

ami = Robot("green") # type: ignore
ami.set_trace("green") # type: ignore

def turn_right(robot):
  for _ in range(3):
    robot.turn_left()

def go_back_home(robot):
  while robot.get_pos() != (1, 1):
    if robot.front_is_clear():
      robot.move()
    else:
      robot.turn_left()

def both_back_home():
  return hubo.get_pos() == (1, 1) and ami.get_pos() == (1, 1)

def search_world(robot):
  if robot.on_beeper():
    robot.pick_beeper()
    print("ami beeper count: ", ami._beeper_bag)
    print("hubo beeper count: ", hubo._beeper_bag)
  elif robot.front_is_clear():
    robot.move()
  elif (not hubo.front_is_clear() and (not hubo.left_is_clear() or not hubo.right_is_clear())):
    go_back_home(hubo)
  else:
    if robot._dir == 3:  # Facing east
      robot.turn_left()
      if robot.front_is_clear():
        robot.move()
      robot.turn_left()
    elif robot._dir == 1:  # Facing west
      turn_right(robot)
      if robot.front_is_clear():
        robot.move()
      turn_right(robot)
    elif robot._dir == 2:  # Facing south
      robot.turn_left()
      if robot.front_is_clear():
        robot.move()
      robot.turn_left()
    elif robot._dir == 0:  # Facing north
      turn_right(robot)
      if robot.front_is_clear():
        robot.move()
      turn_right(robot)

# Move both robots initially
hubo.move()

ami.turn_left()
ami.move()

while True:
  search_world(hubo)
  search_world(ami)

  if both_back_home():
    for robot in [hubo, ami]:
      while robot.carries_beepers():
        robot.drop_beeper()
    break