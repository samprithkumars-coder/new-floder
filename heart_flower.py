import turtle
import math

# Set up the window screen
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.bgcolor("#0a0a1a")  # Dark magical background
screen.title("Beautiful Heart and Flower")

# Create the artist turtle
t = turtle.Turtle()
t.speed(0)  # Fastest drawing speed
t.hideturtle()

# Function to draw a glowing heart in the center
def draw_heart():
    t.penup()
    t.goto(0, -50)
    t.pendown()
    t.color("#ff3366")
    t.begin_fill()
    
    # Mathematical heart shape equation
    for angle in range(0, 360):
        theta = math.radians(angle)
        x = 16 * (math.sin(theta) ** 3) * 15
        y = (13 * math.cos(theta) - 5 * math.cos(2*theta) - 2 * math.cos(3*theta) - math.cos(4*theta)) * 15
        t.goto(x, y)
        
    t.end_fill()

# Function to draw the flower petals without the yellow dot
def draw_flower():
    t.penup()
    t.goto(0, 40)
    t.pendown()
    
    # Draw petals
    for i in range(12):
        t.color("#ff99bb")
        t.begin_fill()
        t.circle(60, 70)
        t.left(110)
        t.circle(60, 70)
        t.end_fill()
        t.left(30)

# Execution sequence
draw_heart()
draw_flower()

# Keep the window open
screen.mainloop()
