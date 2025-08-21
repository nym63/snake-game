import turtle
import random


class Food(turtle.Turtle):
    """Represents the food object in the Snake game."""

    def __init__(self):
        super().__init__()
        # Register and use the GIF image for the food
        turtle.register_shape("donut.gif")
        self.shape("donut.gif")
        self.penup() # Don't draw lines when moving
        self.speed(0)
        self.refresh() # Place the food at a random location

    def refresh(self):
        """Move the food to a random location on the screen."""
        rand_x = random.randint(-280, 280)
        rand_y = random.randint(-280, 280)
        self.goto(rand_x, rand_y)
