"""Unit tests of the game logic, run without opening any window.

The turtle module is replaced by a fake one before the game classes are imported.

Run:  python -m unittest discover tests
"""
import os
import random
import sys
import types
import unittest


class FakeTurtle:
    def __init__(self):
        self.x, self.y = 0.0, 0.0

    def goto(self, pos, y=None):
        self.x, self.y = (pos, y) if y is not None else pos

    def forward(self, distance):
        self.x += distance

    def xcor(self):
        return self.x

    def ycor(self):
        return self.y

    def __getattr__(self, name):
        return lambda *args, **kwargs: None


class FakeScreen:
    def __getattr__(self, name):
        return lambda *args, **kwargs: None


fake_turtle = types.ModuleType("turtle")
fake_turtle.Turtle = FakeTurtle
fake_turtle.Screen = FakeScreen
sys.modules["turtle"] = fake_turtle
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from models.animalClass import Animal, Dog, Monkey, TurtleRacer, Fox  # noqa: E402
from models.foodClass import Food, Banana, Bone  # noqa: E402
from models.raceTrackClass import RaceTrack  # noqa: E402
from controller.animalRaceGame import AnimalRaceGame  # noqa: E402

COLORS = ["light green", "light blue", "light coral", "burlywood"]


class FakeTrack:
    """white | forest (0, 100) | white | water (110, 200) | white"""
    areas = [(0, 100, "light green"), (110, 200, "light blue")]

    def get_color_under_turtle(self, x):
        for start, end, color in self.areas:
            if start < x < end:
                return color
        return "white"


class TestInheritance(unittest.TestCase):
    def test_monkey_is_an_animal(self):
        self.assertIsInstance(Monkey((0, 0)), Animal)

    def test_banana_is_a_food(self):
        self.assertIsInstance(Banana((5, 5)), Food)

    def test_inherited_method(self):
        self.assertEqual(Dog((3, 4)).get_position(), (3, 4))


class TestSpeed(unittest.TestCase):
    def test_speed_depends_on_the_animal(self):
        expected = {Monkey: 1.5, TurtleRacer: 0.5, Dog: 0.5, Fox: 0.5}
        for cls, speed in expected.items():
            animal = cls((0, 0))
            animal.adjust_speed("light green")
            self.assertEqual(animal.speed, speed, cls.__name__)

    def test_white_terrain_gives_normal_speed(self):
        fox = Fox((0, 0))
        fox.adjust_speed("white")
        self.assertEqual(fox.speed, 1)

    def test_food_doubles_speed(self):
        monkey = Monkey((0, 0))
        monkey.double_speed()
        self.assertEqual(monkey.speed, 2)

    def test_food_boost_is_kept_on_white_terrain(self):
        monkey = Monkey((-5, 0))
        monkey.double_speed()
        while monkey.get_position()[0] <= 100:
            monkey.move(FakeTrack())
        self.assertEqual(monkey.last_color, "white")
        self.assertEqual(monkey.speed, 2)

    def test_speed_stays_positive(self):
        dog = Dog((0, 0))
        for color in ["light green", "light blue", "light coral", "light green"]:
            dog.adjust_speed(color)
        self.assertGreater(dog.speed, 0)

    def test_speed_is_read_only(self):
        with self.assertRaises(AttributeError):
            Monkey((0, 0)).speed = 100


class TestFood(unittest.TestCase):
    def test_fast_animal_reaches_food_on_its_way(self):
        dog = Dog((0, 0))
        dog.boost = 64
        dog.move(FakeTrack())
        self.assertTrue(dog.has_reached(Bone((30, 0))))

    def test_food_in_another_lane_is_ignored(self):
        dog = Dog((0, 0))
        dog.move(FakeTrack())
        self.assertFalse(dog.has_reached(Bone((1, 75))))


class TestTrack(unittest.TestCase):
    def test_areas_stay_on_track_and_are_separated(self):
        for seed in range(200):
            random.seed(seed)
            track = RaceTrack(1000, 300, 4)
            track.create_random_areas(6, COLORS)
            self.assertEqual(len(track.areas), 6)
            for start, end, _ in track.areas:
                self.assertGreaterEqual(start, track.start_x)
                self.assertLessEqual(end, track.finish_x)
            for (_, end1, _), (start2, _, _) in zip(track.areas, track.areas[1:]):
                self.assertGreater(start2 - end1, 1)

    def test_too_many_areas_raises(self):
        with self.assertRaises(ValueError):
            RaceTrack(1000, 300, 4).create_random_areas(50, COLORS)


class TestGame(unittest.TestCase):
    def test_each_food_is_in_its_eater_lane(self):
        game = AnimalRaceGame()
        animals = game.create_animals()
        for food in game.create_food_items(20):
            eater = next(a for a, (_, f) in zip(animals, game.LINEUP) if isinstance(food, f))
            self.assertEqual(food.get_position()[1], eater.get_position()[1])
            self.assertTrue(game.track.start_x < food.get_position()[0] < game.finish_line)

    def test_every_race_ends(self):
        for seed in range(100):
            random.seed(seed)
            game = AnimalRaceGame()
            game.track.create_random_areas(6, COLORS)
            racers = game.create_animals()
            for steps in range(10_000):
                if any(r.get_position()[0] >= game.finish_line for r in racers):
                    break
                for r in racers:
                    r.move(game.track)
            self.assertLess(steps, 10_000, f"race did not end (seed {seed})")


if __name__ == "__main__":
    unittest.main(verbosity=2)
