import turtle
t=turtle.Turtle()
t.shape("turtle")

def drawCir(r, x, y, c):
    t.penup()
    t.fillcolor(c)
    t.goto(x, y)
    t.pencolor('black')
    t.begin_fill()
    t.pendown()
    t.circle(r)
    t.end_fill()

def drawRec(a, b, x, y, c):
    t.penup()
    t.fillcolor(c)
    t.goto(x, y)
    t.pencolor('black')
    t.begin_fill()
    t.pendown()
    t.forward(a)
    t.right(90)
    t.forward(b)
    t.right(90)
    t.forward(a)
    t.right(90)
    t.forward(b)
    t.right(90)
    t.end_fill()
      
def drawTri(a, h, x, y, c):
    t.penup()
    t.fillcolor(c)
    t.pencolor('black')
    t.begin_fill()
    t.penup()
    t.goto(x + 0.5 * a, y + h)
    t.pendown()
    t.goto(x, y)
    t.forward(a)
    t.goto(x + 0.5 * a, y + h)
    t.end_fill()

# road
drawRec(640, 75, -320, 0, 'yellow')

# stem
drawRec(40, 75, -320, 75, 'brown')
drawRec(40, 75, -20, 75, 'brown')
drawRec(40, 75, 280, 75, 'brown')

# building
drawRec(60, 100, 40, 100, 'purple')
drawRec(60, 140, 120, 140, 'purple')
drawRec(60, 170, 200, 170, 'purple')

# housewall
drawRec(65, 100, -260, 100, 'purple')
drawRec(65, 100, -180, 100, 'skyblue')
drawRec(65, 100, -100, 100, 'blue')

# window
drawRec(35, 25, -245, 85, 'black')
drawRec(35, 25, -165, 85, 'grey')
drawRec(35, 25, -85, 85, 'purple')

# roof
drawTri(65, 75, -260, 100, 'yellow')
drawTri(65, 75, -180, 100, 'indigo')
drawTri(65, 75, -100, 100, 'red')

# leaf
drawTri(80, 90, -340, 75, 'green')
drawTri(70, 85, -335, 110, 'lightgreen')
drawTri(80, 90, -40, 75, 'lightgreen')
drawTri(70, 85, -35, 110, 'green')
drawTri(80, 90, 260, 75, 'green')
drawTri(70, 85, 265, 110, 'lightgreen')

# car
drawRec(50, 15, -240, -5, 'indigo')
drawRec(100, 25, -265, -20, 'indigo')
drawRec(50, 15, 40, -5, 'lavender')
drawRec(100, 25, 15, -20, 'lavender')
drawCir(10, -240, -55, 'purple')
drawCir(10, -190, -55, 'purple')
drawCir(10, 40, -55, 'purple')
drawCir(10, 90, -55, 'purple')

t.hideturtle()






    
    
