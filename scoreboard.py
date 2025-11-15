from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.l_paddle = 0
        self.r_paddle = 0
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 190)
        self.write(self.l_paddle, align="center", font=("courier", 40, "normal"))
        self.goto(100, 190)
        self.write(self.r_paddle, align="center", font=("courier", 40, "normal"))

    def l_score_inc(self):
        self.l_paddle += 1
        self.update_scoreboard()

    def r_score_inc(self):
        self.r_paddle += 1
        self.update_scoreboard()
