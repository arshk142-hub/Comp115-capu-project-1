import turtle

screen = turtle.Screen()
screen.bgcolor("#0B132B")

t = turtle.Turtle()
t.speed(0)
t.pensize(2)
t.hideturtle()

# Colors for the mandala
colors = [ "red", "orange", "yellow",
    "lime", "cyan", "blue",
    "purple", "magenta"]

# Petal colors
petal_colors = [ "gold", "hot pink",
    "cyan", "white", "violet",
    "lime"
]

# Draw the big mandala pattern
for i in range(36):
    t.color(colors[i % len(colors)])

    for j in range(6):
        t.circle(80)
        t.left(60)

    t.left(10)

# Draw the small mandela
for i in range(12):
    t.color(colors[i % len(colors)])
    t.circle(40)
    t.left(30)

# Mini Corner Mandala
def draw_mini_mandala(x, y):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()

    for i in range(18):
        t.color(colors[i % len(colors)])

        for j in range(6):
            t.circle(25)
            t.left(60)

        t.left(20)

    # Tiny center detail
    for i in range(8):
        t.color(colors[i % len(colors)])
        t.circle(12)
        t.left(45)

# Flower Petal Design
def draw_petals(x, y, size):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()

    for i in range(8):
        t.color(petal_colors[i % len(petal_colors)])

        # Create one petal
        for j in range(2):
            t.circle(size, 60)
            t.left(120)

        t.left(45)

# Draw Four Corner Mandalas
corners = [
    (-250, 250),   # Top Left
    (250, 250),    # Top Right
    (-250, -250),  # Bottom Left
    (250, -250)    # Bottom Right
]

for x, y in corners:
    draw_mini_mandala(x, y)

# Petal Designs Between Mandalas
# Cardinal directions
draw_petals(0, 220, 30)
draw_petals(0, -220, 30)
draw_petals(-220, 0, 30)
draw_petals(220, 0, 30)

# Diagonal spaces
draw_petals(-150, 150, 22)
draw_petals(150, 150, 22)
draw_petals(-150, -150, 22)
draw_petals(150, -150, 22)


turtle.done()

