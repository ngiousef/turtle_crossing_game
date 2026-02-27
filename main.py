from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import ScoreBoard
import time


screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

scoreboard = ScoreBoard()
player = Player()
cars = CarManager()

screen.listen()
screen.onkey(player.go_up, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    cars.create_car()
    cars.move()
    for car in cars.cars:
        if player.distance(car) <20:
            game_is_on = False
            scoreboard.game_over()
    if player.ycor() >= 280:
        player.go_to_start()
        cars.level_up()
        scoreboard.level_up()























screen.exitonclick()