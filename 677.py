import turtle
import math

t = turtle.Turtle()
t.speed(0)
turtle.title("跳动爱心")
sc = turtle.Screen()
sc.tracer(0)

def heart(scale):
    t.penup()
    t.goto(0, -scale*120)
    t.pendown()
    t.fillcolor("#ff4757")
    t.begin_fill()
    for i in range(360):
        rad = math.radians(i)
        x = scale * 16 * math.sin(rad)**3
        y = scale * (13*math.cos(rad)-5*math.cos(2*rad)-2*math.cos(3*rad)-math.cos(4*rad))
        t.goto(x,y)
    t.end_fill()

scale = 1
dir = 0.015
while True:
    t.clear()
    heart(scale)
    scale += dir
    if scale>1.2 or scale<0.8:
        dir = -dir
    sc.update()