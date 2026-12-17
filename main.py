from turtle import Turtle, Screen
# shape -- shakli
# speed -- tezligi
# forward -- oldinga yurish
# left -- chapga burilish
# right -- o'ngga burilish
# tim = Turtle()
# tim.speed(1)
# tim.shape("turtle")
# tim.color("red")
# tim.forward(100)
# tim.left(100)
# tim.forward(100)
# tim.right(100)
# tim.forward(100)
# tim.circle(100)
# screen = Screen() 
# screen.exitonclick()

import turtle as t
t.speed(0)
t.bgcolor("black")
t.color("aqua")
t.hideturtle()
for i in range(190):
    t.circle(i-5)
    t.left(5)


t.done()
