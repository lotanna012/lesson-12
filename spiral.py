import turtle
my_wn = turtle.Screen()
my_wn.bgcolor("light blue")
my_wn.title("Turtle")
my_Pen=turtle.Turtle()
size=0
while True:
    for i in range (4):
        my_Pen.fd(size+1)
        my_Pen.left(90)
        size=size-5
    size=size+1

turtle.done()

