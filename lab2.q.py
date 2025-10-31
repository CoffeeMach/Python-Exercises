#Question 1
#The keyword _____ inverts the sense of the condition: _____ True is False, and _____ False is True.

#Question 2
#A for-loop repeats some instructions a fixed number of times. A _____-loop repeats instructions as long as some condition is True.

#Question 3
#How many times will the last line be executed ?

from cs1robots import *
create_world()   # default world (10 by 10 empty world)
hubo = Robot(beepers = 1000)

while hubo.on_beeper() :
    if hubo.front_is_clear() :
        hubo.pick_beeper()
        hubo.move()
    hubo.drop_beeper() # <--- this line

#Question 4
#What is the output?

if (2+5) <= 8 :
  print ("Part-1")
elif Ture :
  print ("Part-2")
else :
  print ("Part-3")

#Question 5
#In the following code, how many times does the hubo turn left?

from cs1robots import *
create_world()
hubo = Robot(beepers = 1)

hubo.drop_beeper()
while hubo.on_beeper():
  hubo.turn_left()

#Question 6
#What is the output?

if False:
   print ("A")
else:
   print ("B")

#Question 7
#The keyword _____ combines else and if to express many alternative without complicated indentation.

#Question 8
#What is the output?

if not True :
  print ("Part-1")
else :
  print ("Part-2")

#Question 9
#What is the output of the following program?

print(5 >= 6)