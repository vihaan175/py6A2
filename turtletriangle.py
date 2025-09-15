import turtle
turtle.Screen().bgcolor("Green")
sc = turtle.Screen()
sc.setup(400,400)
board = turtle.Turtle()

turtle.title("welcome to the tutrle triangle project")

for i in range(2):
    board.forward(100)
    board.left(120)
    
board.forward(100)

#making 2nd triangle


board.penup()
board.right(150)
board.forward(50)
board.pendown()
board.right(90)
board.forward(100)
board.right(120)
board.forward(100)
board.right(120)
board.forward(100)
turtle.done()




                                        