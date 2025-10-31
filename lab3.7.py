from cs1media import *

# This code converts an image into a black & white poster.

threshold = 100
white = (255, 255, 255)
black = (0, 0, 0)
yellow = (255, 255, 0)
blue = (0, 0, 255)
green = (0, 255, 0)
red = (255, 0, 0)
reversed_red = (255, 255, 255)
reversed_blue = (255, 255, 0)
reversed_green = (0, 255, 255)
reversed_yellow = (0, 0, 255)

image = load_picture('C:/Users/Monster/Desktop/cslab/IMG-20230919-WA0079.jpg')
width, height = image.size()

for y in range(height):
    for x in range(width):
        r, g, b = image.get(x, y)
        neg_r = 255 - r
        neg_g = 255 - g
        neg_b = 255 - b
        image.set(x, y, (neg_r, neg_g, neg_b))
            
image.show()