import math
import turtle

screen = turtle.Screen()
screen.setup(900, 800)
screen.bgcolor("black")
screen.title("I Love You ❤️")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.speed(0)
pen.color("#ffb6c1")

index = 0
points = 120
total = 6 * points


def draw_heart():
    global index

    for _ in range(5):
        if index >= total:
            screen.update()
            screen.ontimer(restart, 1500)
            return

        scale = 11 + index // points
        i = index % points

        t = i * math.tau / points

        x = 16 * math.sin(t) ** 3

        y = (
            13 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t)
        )

        pen.goto(x * scale, y * scale)

        pen.write("I love you", align="center", font=("Arial", 8, "normal"))

        index += 1

    screen.update()
    screen.ontimer(draw_heart, 50)


def restart():
    global index
    pen.clear()
    index = 0
    draw_heart()


draw_heart()
turtle.done()
