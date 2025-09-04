import turtle
import math

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")
t = turtle.Turtle()
t.speed(0)
t.pensize(2)

# Colors used
colors = ["black", "red", "orange", "yellow", "white"]

# Function to draw an arc petal
def draw_petal(radius, angle, color):
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius, angle)
    t.left(180 - angle)
    t.circle(radius, angle)
    t.left(180 - angle)
    t.end_fill()

# Draw the outer orange ring
t.penup()
t.goto(0, -300)
t.pendown()
t.color("orange")
t.begin_fill()
t.circle(300)
t.end_fill()

# Draw inner black circle
t.penup()
t.goto(0, -200)
t.pendown()
t.color("black")
t.begin_fill()
t.circle(200)
t.end_fill()

# Draw petal patterns
def draw_layer(radius, repeat, colors):
    angle = 360 / repeat
    for i in range(repeat):
        t.penup()
        t.goto(0, 0)
        t.setheading(angle * i)
        t.forward(radius)
        t.setheading(angle * i + 90)
        for j, color in enumerate(colors):
            draw_petal(40 - j * 5, 60, color)

draw_layer(200, 12, ["black", "red", "orange", "yellow", "white"])

# Draw the central star/swastik-like pattern
def draw_star():
    t.color("red")
    t.pensize(4)
    for i in range(6):
        t.penup()
        t.goto(0, 0)
        t.setheading(i * 60)
        t.forward(50)
        t.pendown()
        t.forward(50)
        t.right(90)
        t.forward(50)
        t.left(90)
        t.forward(50)
        t.penup()

draw_star()

t.hideturtle()
screen.mainloop()
