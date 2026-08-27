import turtle
import time
import random

# Screen
screen = turtle.Screen()
screen.title("The new and improved SNAKE!")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

# Snake head
head = turtle.Turtle()
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Score
score = 0
high_score = 0

# Score display
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 20, "normal"))

# Food
food = turtle.Turtle()
food.shape("circle")
food.color("green")
food.penup()
food.goto(0, 100)

# Snake body
segments = []

# Controls
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

# Movement
def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)

    if head.direction == "down":
        head.sety(head.ycor() - 20)

    if head.direction == "left":
        head.setx(head.xcor() - 20)

    if head.direction == "right":
        head.setx(head.xcor() + 20)


def reset_game():
    global score
    time.sleep(1)

    head.goto(0, 0)
    head.direction = "stop"

    for segment in segments:
        segment.goto(1000, 1000)

    segments.clear()
    score = 0
    update_scoreboard()


def update_scoreboard():
    pen.clear()
    pen.write(f"Score: {score}  High Score: {high_score}",
              align="center", font=("Courier", 20, "normal"))


# Main game loop
try:
    while True:
        screen.update()

        # Move the body FIRST, using each segment's current (pre-move) position,
        # working backwards from the tail
        for index in range(len(segments) - 1, 0, -1):
            x = segments[index - 1].xcor()
            y = segments[index - 1].ycor()
            segments[index].goto(x, y)

        # Move the first segment to where the head currently is (before the head moves)
        if len(segments) > 0:
            segments[0].goto(head.xcor(), head.ycor())

        # THEN move the head to its new position
        move()

        # Check if food is eaten
        if head.distance(food) < 20:
            x = random.randint(-280, 280)
            y = random.randint(-280, 280)
            food.goto(x, y)

            score += 10
            if score > high_score:
                high_score = score

            # Add a new body segment
            new_segment = turtle.Turtle()
            new_segment.shape("square")
            new_segment.color("grey")
            new_segment.penup()
            segments.append(new_segment)

            update_scoreboard()

        # Check walls
        if (head.xcor() > 290 or head.xcor() < -290 or
                head.ycor() > 290 or head.ycor() < -290):
            reset_game()

        # Check if snake hits itself (skip index 0, which sits right behind the head)
        for segment in segments[1:]:
            if segment.distance(head) < 20:
                reset_game()
                break

        time.sleep(0.1)
except turtle.Terminator:
    pass
