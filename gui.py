import tkinter as tk
from maze import mazes, load_maze, find_symbol, is_valid_move, is_valid_maze
from search import bfs, dfs

CELL = 60

player = {"r": 0, "c": 0, "has_key": False}

def draw_maze(canvas, maze):
    canvas.delete("all")
    for r in range(len(maze)):
        for c in range(len(maze[r])):
            x1 = c * CELL
            y1 = r * CELL
            x2 = x1 + CELL
            y2 = y1 + CELL
            ch = maze[r][c]
            if ch == "#":
                color = "#333333"
            elif ch == "S":
                color = "#4caf50"
            elif ch == "E":
                color = "#e53935"
            elif ch == "K":
                color = "#ffc107"
            else:
                color = "#f5f5f5"
            canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#999999")
            if ch in ["S", "E", "K"]:
                canvas.create_text(x1 + CELL/2, y1 + CELL/2, text=ch, font=("Arial", 20, "bold"))

def draw_path(canvas, path, color):
    points = []
    for state in path:
        r = state[0]
        c = state[1]
        points.append(c * CELL + CELL/2)
        points.append(r * CELL + CELL/2)
    canvas.create_line(points, fill=color, width=6, arrow="last")

def draw_player(canvas):
    x = player["c"] * CELL + CELL/2
    y = player["r"] * CELL + CELL/2
    canvas.create_oval(x - 15, y - 15, x + 15, y + 15, fill="#1565c0", outline="#0d47a1")


root = tk.Tk()
root.title("Escape Maze")

canvas = tk.Canvas(root, width=8 * CELL, height=8 * CELL)
canvas.pack()

current_maze = "Easy"
current_algorithm = bfs
mode = "AI"
grid = load_maze(current_maze)
valid = True #whether the maze on screen passed the same check main.py uses

def show():
    global grid, valid
    grid = load_maze(current_maze)
    draw_maze(canvas, grid)
    valid = is_valid_maze(grid) #the same check main.py does before it solves anything
    if not valid:
        canvas.create_text(4 * CELL, 8 * CELL - 20, text="Invalid", fill="#b71c1c", font=("Arial", 16, "bold"))
        return
    start_r, start_c = find_symbol(grid, "S")
    if mode == "AI":
        start = (start_r, start_c, False)
        path, checked = current_algorithm(grid, start)
        if path is not None:
            draw_path(canvas, path, "#1565c0")
        else:
            canvas.create_text(4 * CELL, 8 * CELL - 20, text="No solution", fill="#b71c1c", font=("Arial", 16, "bold"))
    else:
        player["r"] = start_r
        player["c"] = start_c
        player["has_key"] = False
        draw_player(canvas)

def pick_maze(name):
    global current_maze
    current_maze = name
    show()

def pick_algorithm(algorithm):
    global current_algorithm, mode
    current_algorithm = algorithm
    mode = "AI"
    show()

def pick_mode(new_mode):
    global mode
    mode = new_mode
    show()

def move(dr, dc):
    if mode != "PLAYER" or not valid: #no player on a maze that is not valid
        return
    r = player["r"]
    c = player["c"]
    if not is_valid_move(grid, (r, c), dr, dc):
        return
    player["r"] = r + dr
    player["c"] = c + dc
    if grid[player["r"]][player["c"]] == "K":
        player["has_key"] = True
    draw_maze(canvas, grid)
    draw_player(canvas)
    if grid[player["r"]][player["c"]] == "E":
        if player["has_key"]:
            canvas.create_text(4 * CELL, 4 * CELL, text="You escaped!", fill="#1b5e20", font=("Arial", 24, "bold"))
        else:
            canvas.create_text(4 * CELL, 4 * CELL, text="You need the key first", fill="#b71c1c", font=("Arial", 16, "bold"))

root.bind("<Up>", lambda e: move(-1, 0))
root.bind("<Down>", lambda e: move(1, 0))
root.bind("<Left>", lambda e: move(0, -1))
root.bind("<Right>", lambda e: move(0, 1))

bar = tk.Frame(root)
bar.pack()
tk.Button(bar, text="AI", command=lambda: pick_mode("AI")).pack(side="left")
tk.Button(bar, text="Player", command=lambda: pick_mode("PLAYER")).pack(side="left")

bar2 = tk.Frame(root)
bar2.pack()
for name in mazes:
    tk.Button(bar2, text=name, command=lambda n=name: pick_maze(n)).pack(side="left")

bar3 = tk.Frame(root)
bar3.pack()
tk.Button(bar3, text="BFS", command=lambda: pick_algorithm(bfs)).pack(side="left")
tk.Button(bar3, text="DFS", command=lambda: pick_algorithm(dfs)).pack(side="left")

show()
root.mainloop()