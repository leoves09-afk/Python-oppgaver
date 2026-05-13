from tkinter import *
import random

GAME_WIDTH = 500
GAME_HEIGHT = 500
SPEED = 150
SPACE_SIZE = 50
BODY_PARTS = 3

SNAKE_COLOR = "#00FF00"
FOOD_COLOR = "#FF0000"
BACKGROUND_COLOR = "#000000"


class Snake:

    def __init__(self):
        self.coordinates = []
        self.squares = []

        for i in range(BODY_PARTS):
            self.coordinates.append([0, 0])

        for x, y in self.coordinates:
            square = canvas.create_rectangle(
                x, y, x + SPACE_SIZE, y + SPACE_SIZE,
                fill=SNAKE_COLOR, tag="snake"
            )
            self.squares.append(square)


class Food:

    def __init__(self):
        x = random.randint(0, GAME_WIDTH // SPACE_SIZE - 1) * SPACE_SIZE
        y = random.randint(0, GAME_HEIGHT // SPACE_SIZE - 1) * SPACE_SIZE


        self.coordinates = [x, y]

        canvas.create_oval(
            x, y, x + SPACE_SIZE, y + SPACE_SIZE,
            fill=FOOD_COLOR, tag="food"
        )


def next_turn(snake, food):

    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.coordinates.insert(0, (x, y))

    square = canvas.create_rectangle(
        x, y, x + SPACE_SIZE, y + SPACE_SIZE,
        fill=SNAKE_COLOR
    )

    snake.squares.insert(0, square)

    if x == food.coordinates[0] and y == food.coordinates[1]:

        global score
        score += 1
        label.config(text="Score:" + str(score))

        canvas.delete("food")
        food = Food()

    else:
        snake.coordinates.pop()
        canvas.delete(snake.squares[-1])
        snake.squares.pop()

    if check_collisions(snake):
        game_over()
    else:
        global after_id
        after_id = window.after(SPEED, next_turn, snake, food)


def change_direction(new_direction):

    global direction

    if new_direction == "left" and direction != "right":
        direction = new_direction
    elif new_direction == "right" and direction != "left":
        direction = new_direction
    elif new_direction == "up" and direction != "down":
        direction = new_direction
    elif new_direction == "down" and direction != "up":
        direction = new_direction


def check_collisions(snake):

    x, y = snake.coordinates[0]

    if x < 0 or x >= GAME_WIDTH:
        return True
    if y < 0 or y >= GAME_HEIGHT:
        return True

    for part in snake.coordinates[1:]:
        if x == part[0] and y == part[1]:
            return True

    return False


def game_over():

    canvas.delete(ALL)

    canvas.create_text(
        canvas.winfo_width()/2,
        canvas.winfo_height()/2,
        font=("consolas", 70),
        text="GAME OVER",
        fill="red",
        tag="gameover"
    )


def reset_game():

    global score, direction, after_id

    try:
        if after_id:
            window.after_cancel(after_id)
    except:
        pass

    canvas.delete(ALL)

    score = 0
    direction = "down"

    label.config(text="Score:" + str(score))

    new_snake = Snake()
    new_food = Food()

    next_turn(new_snake, new_food)


window = Tk()
window.title("Snake game")
window.resizable(False, False)

score = 0
direction = "down"
after_id = None

top_frame = Frame(window)
top_frame.pack()

label = Label(top_frame, text="Score:" + str(score), font=("consolas", 40))
label.pack(side=LEFT)

reset_button = Button(top_frame, text="Reset", font=("consolas", 20), command=reset_game)
reset_button.pack(side=LEFT, padx=10)

canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int(screen_width/2 - window_width/2)
y = int(screen_height/2 - window_height/2)

window.geometry(f"{window_width}x{window_height}+{x}+{y}")

window.bind("<Left>", lambda e: change_direction("left"))
window.bind("<Right>", lambda e: change_direction("right"))
window.bind("<Up>", lambda e: change_direction("up"))
window.bind("<Down>", lambda e: change_direction("down"))

window.bind("w", lambda e: change_direction("up"))
window.bind("W", lambda e: change_direction("up"))
window.bind("a", lambda e: change_direction("left"))
window.bind("A", lambda e: change_direction("left"))
window.bind("s", lambda e: change_direction("down"))
window.bind("S", lambda e: change_direction("down"))
window.bind("d", lambda e: change_direction("right"))
window.bind("D", lambda e: change_direction("right"))

snake = Snake()
food = Food()

next_turn(snake, food)

window.mainloop()