import turtle

# Set up the screen and turtle
t = turtle.Turtle()

# Loop 3 times for a 3-sided triangle
for _ in range(3):
    t.forward(100)  # Length of the side
    t.left(120)     # Exterior angle of an equilateral triangle

turtle.done()
