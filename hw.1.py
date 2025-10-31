from cs1robots import *  # You must not modify this.


STUDENT_ID_NUMBER = 20230859  # You MUST assign your 8-digit student ID number.


def robot_control(hubo):
    # hubo.set_trace('blue')
    # hubo.set_pause(0.5)
  hubo.set_trace("red")
  hubo.set_pause(0.1)
    ### END OF CODE SPACE ###
  pass


# You must not modify this.
def main():
    hubo, start = generate_world_and_robot(STUDENT_ID_NUMBER)
    robot_control(hubo)
    generate_minions(start)


# You must not modify this.
if __name__ == '__main__':
    main()
