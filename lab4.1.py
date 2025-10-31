from cs1robots import * # type: ignore

load_world("worlds/add34.wld") # type: ignore
hubo = Robot() # type: ignore
hubo.set_trace("red") # type: ignore

sum = 0
beeper_memory = {}  # Dictionary to store coordinates and beeper counts


def turn_right():
  for i in range(3):
    hubo.turn_left()


def check_and_move():
  # Check if back at the starting position (1, 1)
  if hubo.get_pos() == (1, 1):
    return True  # Indicate the loop should break
  # Move and adjust if the front isn't clear
  if hubo.front_is_clear():
    hubo.move()
  else:
    hubo.turn_left()
    hubo.move()
    hubo.turn_left()
  return False  # Continue the loop


def inspect_and_memorize():
  while True:
    pos = hubo.get_pos()  # Get the current position
    if hubo.on_beeper():
      count = 0
      while hubo.on_beeper():
        hubo.pick_beeper()
        count += 1
      # Memorize the number of beepers at the current position
      beeper_memory[pos] = beeper_memory.get(pos, 0) + count  # Store or update count

    if check_and_move():
      break


def addition():
  global sum

  units_1 = beeper_memory.get((10, 2), 0)  # Get the number of beepers at (10, 2) or 0 if not found
  units_2 = beeper_memory.get((10, 1), 0)
  tens_1 = beeper_memory.get((9, 2), 0)
  tens_2 = beeper_memory.get((9, 1), 0)
  hundreds_1 = beeper_memory.get((8, 2), 0)
  hundreds_2 = beeper_memory.get((8, 1), 0)
  thousands_1 = beeper_memory.get((7, 2), 0)
  thousands_2 = beeper_memory.get((7, 1), 0)

  number_1 = units_1 + tens_1 * 10 + hundreds_1 * 100 + thousands_1 * 1000
  number_2 = units_2 + tens_2 * 10 + hundreds_2 * 100 + thousands_2 * 1000

  sum = number_1 + number_2


def get_digits(n):
  units = n % 10
  tens = (n // 10) % 10
  hundreds = (n // 100) % 10
  thousands = (n // 1000) % 10

  return units, tens, hundreds, thousands


def place_digits():
  units, tens, hundreds, thousands = get_digits(sum)

  hubo.move()

  while True:
    pos = hubo.get_pos()  # Get the current position

    if pos == (7, 1):
      for _ in range (thousands):
        hubo.drop_beeper()
    elif pos == (8, 1):
      for _ in range (hundreds):
        hubo.drop_beeper()
    elif pos == (9, 1):
      for _ in range (tens):
        hubo.drop_beeper()
    elif pos == (10, 1):
      for _ in range (units):
        hubo.drop_beeper()

    if check_and_move():
      break


# Call the combined function
hubo.move()
inspect_and_memorize()
addition()
get_digits(sum)
place_digits()