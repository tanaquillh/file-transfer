import turtle as trtl
import pygame 
ball = trtl.Turtle()
ballimg = "resized_bowlingball.gif"

ball.shapesize()
wn = trtl.Screen()
wn.addshape (ballimg)
 #adding it as shape
pins_hit = ["1" ,"2" ,"3" ,"4" ,"5" ,"6" , "7", "8", "9", "10"]
throw_speed = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
style = ["a", "s", "d", "f", "d"]

#drawing the ball
def draw_ball(bowlingball):
    bowlingball.shape(ballimg)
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

ball.forward(19)
#final commands
wn.onkeypress (speed_1, "1")
wn.onkeypress (speed_2, "2")
wn.onkeypress (speed_3, "3")
wn.onkeypress (speed_4, "4")
wn.onkeypress (speed_5, "5")

draw_ball(ball)
wn.listen()
wn.mainloop()