from turtle import Turtle


class Paddle(Turtle):
    def __init__(self, x_cor, y_cor):
        super().__init__()
        self.shape("square")
        self.penup()
        self.teleport(x_cor, y_cor)
        self.color("blue")
        self.shapesize(1,12)

    def move_right(self):
        if self.xcor()< 470 :
            set_x = self.xcor() + 20
            self.goto(set_x, self.ycor())

    def move_left(self):
        if self.xcor()>-470 :
            set_x = self.xcor() - 20
            self.goto(set_x, self.ycor())