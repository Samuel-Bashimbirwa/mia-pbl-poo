import turtle

from models.assets import image


class Food:
    def __init__(self, color, shape, position):
        self.food = turtle.Turtle()
        self.food.shape(shape)
        self.food.color(color)
        self.food.penup()
        self.food.goto(position)
        self.position = position

    def get_position(self):
        return self.position

    def hide(self):
        self.food.hideturtle()


class Bone(Food):
    def __init__(self, position):
        super().__init__("brown", image("bone.gif"), position)


class Lettuce(Food):
    def __init__(self, position):
        super().__init__("purple", image("lettuce.gif"), position)


class Banana(Food):
    def __init__(self, position):
        super().__init__("orange", image("banana.gif"), position)


class Chick(Food):
    def __init__(self, position):
        super().__init__("red", image("chick.gif"), position)
