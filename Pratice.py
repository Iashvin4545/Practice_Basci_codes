from turtle import *

# Page setup
setup(800, 500)
speed(1)
bgcolor("white")



#red triangle
penup()
goto(-150,100)
pendown()
color("red")
begin_fill()
for i in range(1):
    right(90)
    forward(210)
    left(120)
    forward(200)
    left(120)
    forward(200)
end_fill()

#white star filling
penup()
goto(-87,-6)
pendown()
color("white")
begin_fill()
for i in range(7):
    forward(6)
    right(72)
end_fill()
from turtle import *
#  function of the jorden


# Function to set up the page
def setup_page():
    setup(800, 500)
    speed(3)  # Adjust speed for better drawing
    bgcolor("white")

# Function to draw a rectangle
def draw_rectangle(x, y, width, height, color_name):
    penup()
    goto(x, y)
    pendown()
    color(color_name)
    begin_fill()
    for _ in range(2):
        forward(width)
        right(90)
        forward(height)
        right(90)
    end_fill()

# Function to draw the red triangle
def draw_triangle(x, y, size, color_name):
    penup()
    goto(x, y)
    pendown()
    color(color_name)
    begin_fill()
    right(90)
    for _ in range(1):
        forward(size)
        left(120)
        forward(size)
        left(120)
        forward(size)
    end_fill()

# Function to draw the white star
def draw_star(x, y, size, color_name):
    penup()
    goto(x, y)
    pendown()
    color(color_name)
    begin_fill()
    for _ in range(7):
        forward(size)
        right(1440/7)
    end_fill()

# Main function to draw the flag
def draw_flag():
    draw_rectangle(-150, 100, 320, 198, "black")  # Black base
    draw_rectangle(-150, 35, 320, 68, "white")  # White horizontal band
    draw_rectangle(-150, -34, 320, 65, "green")  # Green horizontal band
    draw_triangle(-150, 100, 200, "red")  # Red triangle
    draw_star(-75, -5, 25, "white")  # White star

# Run the program
setup_page()
draw_flag()
hideturtle()
done()


if position_y >= 50:
        velocity_y = 50
        

hideturtle()
getscreen()._root.mainloop()



def draw_circle_filled(
    center_x: float,
    center_y: float,
    radius: float,
    color: RGBOrA255,
    tilt_angle: float = 0,
    num_segments: int = -1