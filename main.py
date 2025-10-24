from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time
from blocks import Block
import random

PADDLE_POSITION = (0, -290)

screen = Screen()
screen.setup(1200,600)
screen.title("Breakout")
screen.bgcolor("black")
screen.tracer(False)

p = Paddle(0, -280)
ball = Ball()
b1 = Block()
b2 = Block()
b3 = Block()

screen.listen()
screen.onkeypress(p.move_left, "a")
screen.onkeypress(p.move_right, "d")




gameon = True
while gameon==True :
    screen.update()
    time.sleep(ball.pace)
    ball.move()
    while b1.a < 580:
        b1.create_block(280)
        b2.create_block(240)
        b3.create_block(200)

    if ball.xcor()>580 or ball.xcor()<-580 :
        ball.bounce_ver()

    elif ball.ycor()<-290 :
        ball.reset_ball()
        p.teleport(0,-280)

    elif ball.ycor()>270 :
        ball.bounce_hor()

    elif ball.ycor()<-260 and ball.distance(p)<120 :
        ball.sety(-260)
        ball.bounce_paddle()

    elif len(b1.block)==0 and len(b2.block)==0 and len(b3.block)==0 :
        over = Turtle()
        over.ht()
        over.color("red")
        over.goto(-200, 0)
        over.write("YOU WIN", font=("Lato", 90, "bold"))

    for bl1 in b1.block :
        if ball.distance(bl1) <32 :
            ball.bounce_hor()
            bl1.ht()
            b1.remove_box(b1.block.index(bl1))
    for bl2 in b2.block :
        if ball.distance(bl2) <32 :
            ball.bounce_hor()
            bl2.ht()
            b2.remove_box(b2.block.index(bl2))
    for bl3 in b3.block :
        if ball.distance(bl3) <32 :
            ball.bounce_hor()
            bl3.ht()
            del b3.block[b3.block.index(bl3)]







screen.exitonclick()
