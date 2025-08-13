from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.penup()
        self.hideturtle()
        self.color("white")
        self.goto(-20,275)
        self.write(f"Current Score: {self.score}",move=False,align="center",font=("Courier", 18, "normal"))


    def update(self):
        self.score+=1
        self.clear()
        self.write(f"Current Score: {self.score}", move=False, align="center", font=("Courier", 18, "normal"))

    def game_over(self):
        self.goto(0,0)
        self.write(f"Game over, You lose", move=False, align="center", font=("Courier", 18, "normal"))