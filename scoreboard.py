from turtle import Turtle


class Scoreboard(Turtle):
    """Displays and updates the current score and the high score in the Snake game."""

    def __init__(self):
        super().__init__()
        self.score = 0

        # Read the high score from file; if file is missing or invalid, default to 0
        try:
            with open("data.txt", mode="r") as file:
                self.high_score = int(file.read())
        except (FileNotFoundError, ValueError):
            self.high_score = 0

        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0, 260)
        self.update_score_display()

    def update_score_display(self):
        """Clear the previous score and display the updated score and high score."""
        self.clear()
        self.write(
            f"Score: {self.score}      Highest score: {self.high_score}",
            align="center",
            font=("Terminal", 14, "normal")
        )

    def increase_score(self):
        """Increase the score by 1 and update the display."""
        self.score += 1
        self.update_score_display()

    def reset(self):
        """
        Reset the current score.
        Update the high score if the current score exceeds it and save to file.
        """
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt", mode="w") as file:
                file.write(str(self.high_score))

        self.score = 0
        self.update_score_display()
