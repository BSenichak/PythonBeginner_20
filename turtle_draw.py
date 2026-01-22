import turtle

def draw_square(size):
    for _ in range(4):
        turtle.forward(size)
        turtle.right(90)

def draw_triangle(size):
    for _ in range(3):
        turtle.forward(size)
        turtle.left(120)

def draw_circle(radius):
    turtle.circle(radius)

def draw_figure():
    figure = input("Фігура (квадрат/трикутник/коло): ")
    turtle.speed(3)
    if figure == "квадрат":
        draw_square(100)
    elif figure == "трикутник":
        draw_triangle(100)
    elif figure == "коло":
        draw_circle(50)
    turtle.done()

