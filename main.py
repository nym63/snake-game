from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time


def main():
    """Run the Snake game."""
    screen = Screen()
    screen.setup(width=600, height=600)
    screen.bgcolor("black")
    screen.title("Snake Game")
    screen.tracer(0)

    # Create game objects
    snake = Snake()
    donut = Food()
    scoreboard = Scoreboard()

    # Control bindings
    screen.listen()
    screen.onkey(snake.up, "Up")
    screen.onkey(snake.down, "Down")
    screen.onkey(snake.left, "Left")
    screen.onkey(snake.right, "Right")

    # Main game loop
    game_is_on = True
    while game_is_on:
        screen.update()
        time.sleep(.1)
        snake.move()

        # Detect collision with food
        if snake.head.distance(donut) < 15:
            donut.refresh()
            snake.extend()
            scoreboard.increase_score()

        # Detect collision with walls
        if (
                snake.head.xcor() < -290 or snake.head.xcor() > 290 or
                snake.head.ycor() < -290 or snake.head.ycor() > 290
        ):
            scoreboard.reset()
            snake.reset()

        # Detect collision with tail
        for segment in snake.segments[1:]:
            if snake.head.distance(segment) < 5:
                scoreboard.reset()
                snake.reset()

    screen.exitonclick()


if __name__ == "__main__":
    main()
