import turtle
ekran=turtle.Screen()
ekran.bgcolor("red")

kalem=turtle.Turtle()
kalem.pensize(5)
kalem.color("white")
kalem.up()
kalem.goto(0,150)
kalem.down()

for i in range(5):
    kalem.begin_fill()
    kalem.forward(100)
    kalem.right(144)
    kalem.end_fill()
kalem.up()
kalem.goto(-250,-50)
kalem.down()
kalem.begin_fill()
kalem.circle(200)
kalem.end_fill()


kalem.up()
kalem.color("red")
kalem.goto(-175,-5)
kalem.down()
kalem.begin_fill()
kalem.circle(150)
kalem.end_fill()


kalem.fillcolor("white")




"""
for k in range(18):

    for i in range(8):
        kalem.forward(50)
        kalem.right(45)

    kalem.right(45)
    kalem.circle(50)
kalem.speed(10)
"""
turtle.done()
