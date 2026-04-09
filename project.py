import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")  # Set background color
screen.title("Polygon Project")

board = turtle.Turtle()
board.speed(3)
board.pensize(3)

# --- DRAWING AN EQUILATERAL TRIANGLE ---
board.penup()
board.goto(-150, 100) # Move to a starting position
board.pendown()

board.color("black", "yellow") # (Outline color, Fill color)
board.begin_fill()
for _ in range(3):
    board.forward(100)
    board.left(120)  # 360 / 3 = 120
board.end_fill()

# --- DRAWING A RECTANGLE ---
board.penup()
board.goto(50, 100)
board.pendown()

board.color("black", "lightgreen")
board.begin_fill()
for _ in range(2):
    board.forward(120) # Length
    board.left(90)     # 360 / 4 = 90
    board.forward(60)  # Width
    board.left(90)
board.end_fill()

# --- DRAWING A HEXAGON ---
board.penup()
board.goto(-50, -100)
board.pendown()

board.color("black", "purple")
board.begin_fill()
for _ in range(6):
    board.forward(70)
    board.left(60)   # 360 / 6 = 60
board.end_fill()

# Keep the window open
turtle.done()