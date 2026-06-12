import tkinter as tk
import random

# Window settings
WIDTH = 600
HEIGHT = 600
GRID_SIZE = 30
ROWS = HEIGHT // GRID_SIZE
COLS = WIDTH // GRID_SIZE

energy = 100
score = 0
plastics_collected = 0

root = tk.Tk()
root.title("Ocean Guardian: The Plastic Hunter")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="lightblue")
canvas.pack()

# Draw grid
for i in range(0, WIDTH, GRID_SIZE):
    canvas.create_line(i, 0, i, HEIGHT, fill="white")

for i in range(0, HEIGHT, GRID_SIZE):
    canvas.create_line(0, i, WIDTH, i, fill="white")

# Robot starting position
robot_x = 0
robot_y = 0

robot = canvas.create_rectangle(
    robot_x,
    robot_y,
    robot_x + GRID_SIZE,
    robot_y + GRID_SIZE,
    fill="blue"
)

# Generate plastic locations
plastics = []

for _ in range(15):
    x = random.randint(0, COLS - 1) * GRID_SIZE
    y = random.randint(0, ROWS - 1) * GRID_SIZE

    plastic = canvas.create_oval(
        x + 8,
        y + 8,
        x + 22,
        y + 22,
        fill="yellow"
    )

    plastics.append((plastic, x, y))

# Score display
info_text = canvas.create_text(
    300,
    15,
    text=f"Energy: {energy}    Score: {score}",
    font=("Arial", 14, "bold")
)

def update_info():
    canvas.itemconfig(
        info_text,
        text=f"Energy: {energy}    Score: {score}"
    )

def check_collision():
    global score, plastics_collected

    robot_coords = canvas.coords(robot)

    for plastic in plastics[:]:
        item, px, py = plastic

        if px == robot_coords[0] and py == robot_coords[1]:
            canvas.delete(item)
            plastics.remove(plastic)

            score += 10
            plastics_collected += 1

            update_info()

            if plastics_collected >= 15:
                canvas.create_text(
                    WIDTH//2,
                    HEIGHT//2,
                    text="YOU CLEANED THE OCEAN! 🌊",
                    font=("Arial", 24, "bold"),
                    fill="green"
                )

def move_robot(dx, dy):
    global robot_x, robot_y, energy

    if energy <= 0:
        return

    new_x = robot_x + dx * GRID_SIZE
    new_y = robot_y + dy * GRID_SIZE

    if 0 <= new_x < WIDTH and 0 <= new_y < HEIGHT:
        canvas.move(robot, dx * GRID_SIZE, dy * GRID_SIZE)

        robot_x = new_x
        robot_y = new_y

        energy -= 1
        update_info()

        check_collision()

        if energy <= 0:
            canvas.create_text(
                WIDTH//2,
                HEIGHT//2,
                text="OUT OF ENERGY!",
                font=("Arial", 24, "bold"),
                fill="red"
            )

def key_press(event):
    if event.keysym == "Up":
        move_robot(0, -1)

    elif event.keysym == "Down":
        move_robot(0, 1)

    elif event.keysym == "Left":
        move_robot(-1, 0)

    elif event.keysym == "Right":
        move_robot(1, 0)

root.bind("<Key>", key_press)

root.mainloop()