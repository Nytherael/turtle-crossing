from turtle import Turtle
from scoreboard import Scoreboard

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

score = Scoreboard()

class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.color("black")
        self.shape("turtle")
        self.shapesize(0.95)
        self.penup()
        self.setheading(90)
        self.reset()
        self.screen.onkey(self.move_up, "Up")

    def move_up(self):
        x_cor = self.xcor()
        y_cor = self.ycor()
        self.goto(x_cor, y_cor + MOVE_DISTANCE)

    def reset(self):
        self.goto(STARTING_POSITION)

    def finish_line(self):
        if self.ycor() == FINISH_LINE_Y:
            return True
        else:
            return False


