import turtle

def gol():
    for i in range(6):
        t.circle(60, 60)
        t.left(120)
        t.circle(60, 60)
        t.left(60)

t = turtle.Turtle()
t.color("red")
t.speed(5)

gol()

t.color("green")
t.right(90)
t.forward(100)

turtle.done()
