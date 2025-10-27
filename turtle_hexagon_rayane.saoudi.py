import turtle
inesta = turtle.Turtle()
color_list = ['#003A6B', '#1B5886', '#3776A1', '#5293BB', '#6EBAD6', '#89CFF1']
inesta.speed(2)
inesta.pensize(input("enter the pen size "))

for i in range(6):
    inesta.pensize(input("enter the pen size "))
    inesta.pencolor(color_list[i])
    inesta.forward(100)
    inesta.right(60)


turtle.done()