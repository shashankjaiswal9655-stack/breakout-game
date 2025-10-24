from turtle import Turtle
from random import randint

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.teleport(0,-260)
        self.x_increment = randint(5,25)
        self.y_increment = 10
        self.pace = 0.1

    def move(self):
        set_x = self.xcor() + self.x_increment
        set_y = self.ycor() + self.y_increment
        self.goto(set_x, set_y)

    def bounce_hor(self):
        self.y_increment *= -1

    def bounce_ver(self):
        self.x_increment *= -1

    def bounce_paddle(self):
        self.y_increment *= -1
        if self.x_increment > 0 :
            self.x_increment = randint(5,25)
        else :
            self.x_increment = randint(5, 25)
            self.x_increment *= -1
        self.pace *= 0.9

    def reset_ball(self):
        self.teleport(0,-260)
        self.y_increment *= -1
        self.pace = 0.1

