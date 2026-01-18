import turtle

wn = turtle.Screen()
wn.bgcolor("light green") 
wn.title("Polygons with Turtle") 

t = turtle.Turtle()
t.speed(2) 

def draw_polygon(num_sides, side_length, pen_color, fill_color, position):
    """
    Draws a regular polygon with a specified number of sides, length,
    colors, and starting position.
    """
    t.penup() 
    t.goto(position) 
    t.pendown()

    t.color(pen_color, fill_color) 
    t.begin_fill() 

    angle = 360 / num_sides
    for _ in range(num_sides):
        t.forward(side_length)
        t.right(angle)
    
    t.end_fill() 

draw_polygon(num_sides=3, side_length=100, pen_color="red", fill_color="yellow", position=(-200, 50))

t.penup()
t.goto(-50, 50)
t.pendown()
t.color("blue", "orange")
t.begin_fill()
for i in range(4):
    if i % 2 == 0:
        t.forward(150) 
    else:
        t.forward(80) 
    t.right(90)
t.end_fill()

draw_polygon(num_sides=6, side_length=70, pen_color="purple", fill_color="cyan", position=(150, 50))


t.hideturtle() 
turtle.done()  
