from turtle import Turtle, Screen
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

class Snake:
    def __init__(self):
        self.snake_segments = []
        self.create_snake()

    def create_snake(self):
        for i in range(3):
            snake_segment = Turtle("square")
            snake_segment.color("orange")
            snake_segment.penup()
            snake_segment.goto(x=-20 * i, y=0)
            self.snake_segments.append(snake_segment)

    def move(self):
        screen.update()
        for seg_num in range(len(self.snake_segments)-1,0,-1):
            self.snake_segments[seg_num].goto(self.snake_segments[seg_num-1].xcor(), self.snake_segments[seg_num-1].ycor())
            time.sleep(0.1)
        self.snake_segments[0].forward(20)

    def up(self):
        self.snake_segments[0].setheading(90)

    def down(self):
        self.snake_segments[0].setheading(270)

    def left(self):
        self.snake_segments[0].setheading(180)

    def right(self):
        self.snake_segments[0].setheading(0)


snake = Snake()
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")    
screen.onkey(snake.right, "Right")

game_is_on = True

while game_is_on:
    snake.move()

screen.exitonclick()
