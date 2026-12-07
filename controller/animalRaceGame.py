import random

from models.animalClass import Monkey, Dog, TurtleRacer, Fox
from models.foodClass import Banana, Bone, Lettuce, Chick
from models.raceTrackClass import RaceTrack
from models.assets import register_images


class AnimalRaceGame:
    # Lane order: lane i holds LINEUP[i] animal, and its favorite food.
    LINEUP = [
        (Monkey, Banana),
        (Dog, Bone),
        (TurtleRacer, Lettuce),
        (Fox, Chick),
    ]

    def __init__(self):
        self.track = RaceTrack(1000, 300, len(self.LINEUP))  # 4 lanes: monkey, dog, turtle, fox
        register_images(self.track.screen)  # Must be done before creating any animal or food.
        self.finish_line = self.track.finish_x

    def create_animals(self):
        # Each animal starts in the center of its own lane.
        lanes = self.track.lane_ys
        return tuple(animal_class((self.track.start_x, lanes[i]))
                     for i, (animal_class, _) in enumerate(self.LINEUP))

    def create_food_items(self, num_items):
        # Foods stay away from the start and finish lines.
        min_x = self.track.start_x + 50
        max_x = self.track.finish_x - 50
        lanes = self.track.lane_ys
        food_classes = [food_class for _, food_class in self.LINEUP]

        def make(food_class):
            # A food is always put in the lane of the animal that eats it.
            lane = lanes[food_classes.index(food_class)]
            return food_class((random.randint(min_x, max_x), lane))

        # One food of each type is guaranteed, the rest is random.
        foods = [make(food_class) for food_class in food_classes]
        extra = max(0, num_items - len(food_classes))
        foods += [make(random.choice(food_classes)) for _ in range(extra)]

        return foods
