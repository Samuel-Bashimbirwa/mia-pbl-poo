import turtle
import random

# Empty space (in pixels) kept around the track inside the window,
# so the border and the winner message are never cut off.
WINDOW_MARGIN = 100


# The RaceTrack class sets up and manages the race track where the animals will compete.
class RaceTrack:
    def __init__(self, width, height, num_lanes=4):
        # Initialize the screen for the race (bigger than the track itself).
        self.screen = turtle.Screen()
        self.screen.title("Animal Race Game")
        self.screen.bgcolor("white")
        self.screen.setup(width=width + WINDOW_MARGIN, height=height + WINDOW_MARGIN)
        # Manual refresh: we draw everything, then call screen.update().
        # The animation runs at the same pace on every computer.
        self.screen.tracer(0)
        # Initialize the turtle that will draw the track.
        self.track = turtle.Turtle()
        self.track.hideturtle()
        # Store the width and height of the track.
        self.width = width
        self.height = height
        # Start and finish lines: 50 px inside each end of the track.
        self.start_x = -width // 2 + 50
        self.finish_x = width // 2 - 50
        # Lanes: one per animal (monkey, dog, turtle, fox).
        self.num_lanes = num_lanes
        lane_height = self.height / self.num_lanes
        # y coordinate of the center of each lane, from top to bottom.
        self.lane_ys = [round(self.height / 2 - lane_height * (i + 0.5)) for i in range(self.num_lanes)]
        # List to keep track of different areas on the track: (start_x, end_x, color).
        self.areas = []

    # Method to draw a colored area on the track.
    def draw_area(self, color, start_x, area_width):
        self.track.penup()
        self.track.goto(start_x, self.height // 2)
        self.track.pendown()
        self.track.color(color)
        self.track.begin_fill()
        for _ in range(2):
            self.track.forward(area_width)
            self.track.right(90)
            self.track.forward(self.height)
            self.track.right(90)
        self.track.end_fill()
        self.areas.append((start_x, start_x + area_width, color))

    # Method to draw lanes and boundaries for the race.
    def draw_lanes(self):
        left, right = -self.width / 2, self.width / 2
        top, bottom = self.height / 2, -self.height / 2

        # Border (a rectangle through the 4 corners)
        self.track.penup()
        self.track.pen(pensize=5, pencolor="black")
        self.track.goto(left, top)
        self.track.pendown()
        for corner in [(right, top), (right, bottom), (left, bottom), (left, top)]:
            self.track.goto(corner)

        # Draw the separation lines between lanes
        self.track.penup()
        self.track.pen(pensize=2, pencolor="orange")
        lane_height = self.height / self.num_lanes
        for i in range(1, self.num_lanes):
            y = top - i * lane_height
            self.track.penup()
            self.track.goto(left, y)
            self.track.pendown()
            self.track.goto(right, y)
        self.track.penup()

    # Method to draw a vertical line (used for the start and finish lines).
    def draw_vertical_line(self, x, color):
        self.track.penup()
        self.track.pen(pensize=4, pencolor=color)
        self.track.goto(x, self.height / 2)
        self.track.pendown()
        self.track.goto(x, -self.height / 2)
        self.track.penup()

    # Method to create random colored areas on the track.
    # The track (between start and finish) is cut into num_areas equal slots;
    # each slot holds one area, followed by at least min_gap px of white.
    # So areas never overlap, never leave the track, and are always separated by white.
    def create_random_areas(self, num_areas, colors, min_width=50, max_width=150, min_gap=20):
        slot = (self.finish_x - self.start_x) // num_areas
        if slot < min_width + min_gap:
            raise ValueError(f"Too many areas ({num_areas}) for a track of width {self.width}")

        for i in range(num_areas):
            area_width = random.randint(min_width, min(max_width, slot - min_gap))
            offset = random.randint(0, slot - min_gap - area_width)
            start_x = self.start_x + i * slot + offset
            self.draw_area(random.choice(colors), start_x, area_width)

    def get_color_under_turtle(self, x):
        for area_start, area_end, color in self.areas:
            if area_start < x < area_end:
                return color
        return "white"
