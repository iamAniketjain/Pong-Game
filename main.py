print("hello world")
from turtle import  Screen
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard
import time

my_screen = Screen()
my_screen.setup(height=500,width=800)
my_screen.bgcolor("black")
my_screen.tracer(0)
my_screen.title("Pong Game")
L_paddle = Paddle((-360,0))
R_paddle = Paddle((350,0))

my_screen.listen()
my_screen.onkey(fun=R_paddle.go_up,key="Up")
my_screen.onkey(fun=R_paddle.go_down,key="Down")

my_screen.onkey(fun=L_paddle.go_up,key="w")
my_screen.onkey(fun=L_paddle.go_down,key="s")

ball = Ball()
score = ScoreBoard()
is_game_on = True
while is_game_on:
    time.sleep(ball.move_speed)
    my_screen.update()
    ball.move()

    if ball.ycor() >= 250 or ball.ycor() <= -250:
        ball.y_bounce()

    if ball.distance(R_paddle) < 50 and ball.xcor() > 330 or ball.distance(L_paddle) < 50 and ball.xcor() < -340:
        ball.x_bounce()

    if ball.xcor() > 380 :
        ball.reset_position()
        score.l_score_inc()
    elif ball.xcor() < -380:
        ball.reset_position()
        score.r_score_inc()

my_screen.exitonclick()