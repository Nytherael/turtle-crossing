import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)


player = Player()
score = Scoreboard()
car_manager = CarManager()

screen.listen()

game_is_on = True

def exit_game():
    """Closes the game"""
    global game_is_on
    game_is_on = False

def remove_cars():
    """Removes the cars from memory"""
    for car in car_manager.all_cars[:]:
        car_manager.all_cars.remove(car)
        car.hideturtle()
        del car

screen.onkey(exit_game, "Escape")
score.update_scoreboard()
while game_is_on:
    time.sleep(.1)
    screen.update()

    # Create the cars
    car_manager.create_car()
    # Move the cars
    car_manager.move_cars()

    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            player.reset()
            remove_cars()
            score.level = 1
            score.update_scoreboard()
            car_manager.car_speed = 5

    # Finish Line
    if player.finish_line():
        remove_cars()
        player.reset()
        score.increase_level()
        score.update_scoreboard()
        car_manager.level_up()
