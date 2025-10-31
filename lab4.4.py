import math

sin = math.sin
pi  = math.pi

desired_width = 40 # desired width of the output

for i in range(41) :
  x = float(i) / 40.0 * 2 * pi
  value = math.sin(x)
  character_count_per_line =  int((value + 1) * desired_width)
    
  output_str = '#' * character_count_per_line
  print (output_str)