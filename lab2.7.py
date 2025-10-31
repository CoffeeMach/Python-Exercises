from cs1robots import *
import random

rows = random.randint(2,15)
columns = random.randint(2,15)

counter_rows = 0

create_world(avenues=columns, streets=rows)
hubo = Robot()
hubo.set_trace("red")

def even_rows():
  if rows % 2 == 0:
    return True
    
def odd_rows():
  if rows % 2 != 0:
    return True

def turn_right():
  for i in range(3):
    hubo.turn_left()

def terminate():
  if (rows-1) * columns == counter_rows:
    return True
  else:
    return False

def move_to_end():
  global counter_rows

  while terminate() == False:
    hubo.move()
    counter_rows += 1

    while hubo.front_is_clear() == False and terminate() == False:
      if even_rows() == True:
        if counter_rows % 2 == 0:
          hubo.turn_left()
          hubo.move()
          hubo.turn_left()
        elif counter_rows % 2 != 0:
          turn_right()
          hubo.move()
          turn_right()
      elif odd_rows() == True:
        if (counter_rows/(rows-1)) % 2 == 0:
          hubo.turn_left()
          hubo.move()
          hubo.turn_left()
        elif (counter_rows/(rows-1)) % 2 != 0:
          turn_right()
          hubo.move()
          turn_right()


hubo.turn_left()  # turn left to start so that the robot faces up
move_to_end()