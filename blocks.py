from turtle import Turtle
from random import choice, randint

COLORS = ["#eb4034", "#4d300c", "#d9e69c", "#64ed32", "#98f5af", "#399674", "#0693ba", "#6389cf"]

class Block():
    def __init__(self):
        self.block = []
        self.a = -580

    def create_block(self, column):
        box = Turtle("square")
        box.penup()
        box.color(choice(COLORS))

        # c = randint(2, 3)
        box.teleport(self.a, column)
        box.shapesize(1, 4)
        self.a += 101
        self.block.append(box)

    def remove_box(self, id):
        self.block.pop(id)


