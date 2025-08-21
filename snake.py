from turtle import Turtle

MOVE_DISTANCE = 10  # Distance each segment moves per update


class Snake:
    """Represents the Snake in the game."""

    def __init__(self):
        """Initialize the snake with three segments."""
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        """Create the initial snake segments and position them on screen."""
        x_pos = 0
        y_pos = 0
        for i in range(3):
            self.segments.append(Turtle(shape="square"))
            self.segments[i].penup()
            self.segments[i].color("white")
            self.segments[i].shapesize(0.75, 0.75)
            self.segments[i].setpos(x_pos, y_pos)
            x_pos -= 15 # Position next segment to the left

    def move(self):
        """Move the snake forward by moving each segment to the position of the previous one."""
        for i in range(len(self.segments) - 1, 0, - 1):
            new_x = self.segments[i-1].xcor()
            new_y = self.segments[i-1].ycor()
            self.segments[i].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        """Change the snake's heading to up unless it's currently moving down."""
        if self.head.heading() != 270:
            self.head.setheading(90)

    def down(self):
        """Change the snake's heading to down unless it's currently moving up."""
        if self.head.heading() != 90:
            self.head.setheading(270)

    def left(self):
        """Change the snake's heading to left unless it's currently moving right."""
        if self.head.heading() != 0:
            self.head.setheading(180)

    def right(self):
        """Change the snake's heading to right unless it's currently moving left."""
        if self.head.heading() != 180:
            self.head.setheading(0)

    def extend(self):
        """Add a new segment to the snake at the position of the last segment."""
        self.segments.append(Turtle(shape="square"))
        self.segments[-1].penup()
        self.segments[-1].color("white")
        self.segments[-1].shapesize(0.75, 0.75)
        x_pos = self.segments[-2].xcor()
        y_pos = self.segments[-2].ycor()
        self.segments[-1].setpos(x_pos, y_pos)

    def reset(self):
        """Reset the snake to its initial state."""
        for seg in self.segments:
            seg.goto(1000, 1000) # Move off-screen
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]
