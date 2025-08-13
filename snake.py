from turtle import Turtle
class Snake:
    def __init__(self):
        self.block=[]
        self.create_snake()
        self.head=self.block[0]

    def create_snake(self):
        for position in range(0,3):
            self.add_block(position)

    def add_block(self, position):
        hi = Turtle(shape="square")
        hi.color("white")
        hi.penup()
        if isinstance(position, tuple):
            hi.goto(position)
        else:
            hi.goto(x=-20 * position, y=0)
        self.block.append(hi)

    def extend(self):
        self.add_block(self.block[-1].position())


    def move(self):
        for i in range(len(self.block)-1,0,-1):
            x = self.block[i-1].xcor()
            y = self.block[i-1].ycor()
            self.block[i].goto(x,y)
        self.head.forward(20)

    def up(self):
        if self.head.heading()!=270:
            self.head.setheading(90)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)