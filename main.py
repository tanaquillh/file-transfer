import turtle as trtl
import random as rand
ball = trtl.Turtle()
ballimg = "resized_bowlingball.gif"
ball.left(90)
ball.penup()

ball.shapesize()
wn = trtl.Screen()
wn.addshape (ballimg)
 #adding it as shape
pins_hit = ["1" ,"2" ,"3" ,"4" ,"5" ,"6" , "7", "8", "9", "10"]


#drawing the ball
def draw_ball(bowlingball):
    bowlingball.shape(ballimg)
    bowlingball.goto(-4,0)
    wn.update()

#speed and throwing the ball
def speed_1 ():
    ball.speed(2)
def speed_2():
    ball.speed(4)
def speed_3():
    ball.speed(6)
def speed_4():
    ball.speed(8)
def speed_5():
    ball.speed(10)
#roll speed   
def rollball():
    ball.forward(110)
#printing the score
def score_print():
    scoring = trtl.Turtle()
    pins_hit = ["1" ,"2" ,"3" ,"4" ,"5" ,"6" , "7", "8", "9", "10"]
    score = rand.choice(pins_hit)
    scoring.goto(-4, 110)
    scoring.write(score, font=("Arial", 74, "bold"))
    print (score)
    
#final commands
wn.onkeypress (speed_1, "1")
wn.onkeypress (speed_2, "2")
wn.onkeypress (speed_3, "3")
wn.onkeypress (speed_4, "4")
wn.onkeypress (speed_5, "5")
wn.onkeypress (rollball, "a")
wn.onkeypress (score_print, "t")
draw_ball(ball)
wn.listen()
wn.bgpic("backg.gif")
wn.mainloop()