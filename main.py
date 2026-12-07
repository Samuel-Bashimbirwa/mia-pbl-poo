import time
import tkinter
import turtle

from controller.animalRaceGame import AnimalRaceGame
from models.foodClass import Banana, Bone, Lettuce, Chick

FRAME_DELAY = 0.01  # seconds between two images of the animation


def run_race():
    game = AnimalRaceGame()
    track = game.track

    # Draw the track first (colored areas under the lines)
    # light green = singe, light blue = tortue, light coral = renard, burlywood = chien
    track.create_random_areas(6, ["light green", "light blue", "light coral", "burlywood"])
    track.draw_lanes()
    track.draw_vertical_line(track.start_x, "gray")
    track.draw_vertical_line(game.finish_line, "black")

    # Then the animals and the food (drawn on top of the track)
    monkey, dog, turtle_racer, fox = game.create_animals()
    foods = game.create_food_items(6)
    track.screen.update()

    # Which animal eats which food
    eaters = [
        (monkey, Banana),
        (dog, Bone),
        (turtle_racer, Lettuce),
        (fox, Chick),
    ]
    racers = [monkey, dog, turtle_racer, fox]

    while all(racer.get_position()[0] < game.finish_line for racer in racers):
        for racer in racers:
            racer.move(track)

        for food in foods[:]:
            for animal, food_type in eaters:
                if isinstance(food, food_type) and animal.has_reached(food):
                    animal.double_speed()
                    food.hide()
                    foods.remove(food)
                    break

        track.screen.update()
        time.sleep(FRAME_DELAY)

    winners = []
    if monkey.get_position()[0] >= game.finish_line:
        winners.append("Monkey")
    if dog.get_position()[0] >= game.finish_line:
        winners.append("Dog")
    if turtle_racer.get_position()[0] >= game.finish_line:
        winners.append("Turtle")
    if fox.get_position()[0] >= game.finish_line:
        winners.append("Fox")

    if len(winners) > 1:
        display_text = "It's a tie between: " + ", ".join(winners)
    else:
        display_text = f"The winner is: {winners[0]}"

    # Display the winner in the window (above the track)
    winner_turtle = turtle.Turtle()
    winner_turtle.penup()
    winner_turtle.hideturtle()
    winner_turtle.goto(0, track.height / 2 + 10)
    winner_turtle.write(display_text, align="center", font=("Arial", 20, "bold"))
    track.screen.update()

    return winners


def main():
    try:
        run_race()
        turtle.done()  # keep the window open until the user closes it
    except (turtle.Terminator, tkinter.TclError):
        pass  # the window was closed during the race: just quit quietly


if __name__ == "__main__":
    main()
