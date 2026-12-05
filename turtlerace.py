from turtle import Turtle, Screen
import random


screen = Screen()
screen.setup(width=500, height=400)
user_input = screen.textinput(title="Make your bet", prompt="Which turtle will win the race (choose one of the seven colours of the rainbow) ? Enter a color: ")
color = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
positions = [100, 70, 40, 10, -20, -50, -80]
turtle_list = []
is_race_on = False

for i in range(7):
    tim = Turtle(shape="turtle")
    tim.color(color[i])
    tim.penup()
    tim.goto(x=-240, y=positions[i])
    turtle_list.append(tim)

if user_input.lower() in color:
    is_race_on = True
else:
    print("Invalid color choice. Please choose a color from the rainbow (red, orange, yellow, green, blue, indigo, violet).")
    user_input = screen.textinput(title="Make your bet", prompt="Wrong Input! (choose one of the seven colours of the rainbow) ? Enter a color: ")
    if user_input.lower() in color:
        is_race_on = True

while is_race_on:
    
    for turtle in turtle_list:
            if turtle.xcor() > 230:
                is_race_on = False
                winning_color = turtle.pencolor()
                if winning_color == user_input.lower():
                    print(f"You've won! The {winning_color.upper()} turtle is the winner!")
                    screen.bgcolor(winning_color)
                    screen.title(f"You've won! The {winning_color.upper()} turtle is the winner!")
                else:
                    print(f"You've lost! The {winning_color.upper()} turtle is the winner!")
                    screen.bgcolor(winning_color)
                    screen.title(f"You've lost! The {winning_color.upper()} turtle is the winner!")
                break
            rand_distance = random.randint(0, 10)
            turtle.forward(rand_distance)
# screen.listen()

# def move_forward():
#     tim.forward(10)

# def move_backward():
#     tim.backward(10)

# def turn_left():
#     tim.left(10)

# def turn_right():
#     tim.right(10)

# def clear_screen():
#     tim.clear()
#     tim.penup()
#     tim.home()
#     tim.pendown()


# screen.onkey(key="w", fun=move_forward)
# screen.onkey(key="s", fun=move_backward)
# screen.onkey(key="a", fun=turn_left)
# screen.onkey(key="d", fun=turn_right)
# screen.onkey(key="c", fun=clear_screen)
screen.exitonclick()


