import turtle

from models.assets import image

# Terrain colors (one favorite zone per animal)
FOREST = "light green"   # monkey
WATER = "light blue"     # turtle
FOX_ZONE = "light coral" # fox
DOG_ZONE = "burlywood"   # dog (dirt path)

# Terrain speeds
FAVORITE_SPEED = 1.5
NORMAL_SPEED = 1
RIVAL_SPEED = 0.5

# An animal "touches" a food when it is closer than this (in pixels).
REACH = 10


# The Animal class represents a generic animal in the race.
# It includes basic attributes and methods that all animals will share.
class Animal:
    def __init__(self, shape, color, start_pos):
        # Initialize a turtle object to represent the animal on the screen.
        self.turtle = turtle.Turtle()
        self.turtle.shape(shape)  # Set the shape of the turtle to represent the animal.
        self.turtle.color(color)  # Set the color of the turtle.
        self.turtle.penup()  # Lift the pen so the turtle does not draw on the screen.
        self.turtle.goto(start_pos)  # Move the turtle to the starting position.
        self.terrain_speed = NORMAL_SPEED  # Speed given by the terrain under the animal.
        self.boost = 1  # Multiplier earned by eating food (kept until the end of the race).
        self.last_color = "white"  # Track the last terrain color the animal was on.
        self.previous_x = start_pos[0]  # x before the last move (used to detect food).

    # The real speed = terrain speed x food boost.
    # It is a read-only property: it is computed, never stored.
    @property
    def speed(self):
        return self.terrain_speed * self.boost

    # Method to move the animal forward based on its speed.
    def move(self, track):
        self.previous_x = self.turtle.xcor()
        self.turtle.forward(self.speed)
        self.check_area(track)  # Check the terrain under the animal and adjust speed if needed.

    # Method to get the current position of the animal.
    def get_position(self):
        return self.turtle.xcor(), self.turtle.ycor()

    # Method to double the speed of the animal, used when the animal finds food.
    def double_speed(self):
        self.boost *= 2

    # True if the food is in the animal's lane and was passed during the last move.
    def has_reached(self, food):
        food_x, food_y = food.get_position()
        x, y = self.get_position()
        return abs(y - food_y) < REACH and self.previous_x - REACH < food_x < x + REACH

    # Method to check the terrain color under the animal and adjust speed accordingly.
    def check_area(self, track):
        current_x = self.turtle.xcor()  # Get the current x-coordinate of the turtle.
        current_color = track.get_color_under_turtle(current_x)  # Get the color of the track under the turtle.
        if current_color != self.last_color:  # If the terrain color has changed,
            self.adjust_speed(current_color)  # Adjust the speed based on the new terrain color.
            self.last_color = current_color  # Update the last color to the new terrain color.

    # Placeholder method to adjust speed based on the terrain color.
    # Each subclass redefines it (polymorphism).
    def adjust_speed(self, color):
        pass


# The Dog class represents a dog in the race.
# It is faster on its own zone (burlywood) and slower on the other animals' zones.
class Dog(Animal):
    def __init__(self, start_pos):
        super().__init__(image("dog.gif"), "brown", start_pos)  # Initialize with a dog shape and brown color.

    def adjust_speed(self, color):
        if color == DOG_ZONE:
            self.terrain_speed = FAVORITE_SPEED
        elif color in (FOREST, WATER, FOX_ZONE):
            self.terrain_speed = RIVAL_SPEED
        else:  # Normal terrain.
            self.terrain_speed = NORMAL_SPEED


# The TurtleRacer class represents a turtle in the race.
class TurtleRacer(Animal):
    def __init__(self, start_pos):
        super().__init__("turtle", "green", start_pos)  # Initialize with a turtle shape and green color.

    def adjust_speed(self, color):
        if color == WATER:
            self.terrain_speed = FAVORITE_SPEED
        elif color in (FOREST, FOX_ZONE, DOG_ZONE):
            self.terrain_speed = RIVAL_SPEED
        else:  # Normal terrain.
            self.terrain_speed = NORMAL_SPEED


# The Monkey class represents a monkey in the race.
class Monkey(Animal):
    def __init__(self, start_pos):
        super().__init__(image("monkey.gif"), "orange", start_pos)  # Initialize with a monkey shape and orange color.

    def adjust_speed(self, color):
        if color == FOREST:
            self.terrain_speed = FAVORITE_SPEED
        elif color in (WATER, FOX_ZONE, DOG_ZONE):
            self.terrain_speed = RIVAL_SPEED
        else:  # Normal terrain.
            self.terrain_speed = NORMAL_SPEED


# The Fox class represents a fox in the race.
class Fox(Animal):
    def __init__(self, start_pos):
        super().__init__(image("fox.gif"), "light coral", start_pos)  # Initialize with a fox shape and light red color.

    def adjust_speed(self, color):
        if color == FOX_ZONE:
            self.terrain_speed = FAVORITE_SPEED
        elif color in (FOREST, WATER, DOG_ZONE):
            self.terrain_speed = RIVAL_SPEED
        else:  # Normal terrain.
            self.terrain_speed = NORMAL_SPEED
