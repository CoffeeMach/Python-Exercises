import math

sin = math.sin
pi  = math.pi

N = int(input("How many steps?: "))

for i in range(N+1):
    x = (float(i) * 2 * pi) / (N)
    print (sin(x))