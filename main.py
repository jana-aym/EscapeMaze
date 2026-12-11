import time
from maze import load_maze, print_maze, find_symbol, is_valid_move, is_valid_maze, get_children , mazes
from search import bfs, dfs, get_solution_path

def run(algorithm, maze):
    start = find_symbol(maze, "S")
    start_state = (start[0], start[1], False)  # (row, col, has_key)
    t0 = time.time()
    path, checked = algorithm(maze, start_state)
    t1 = time.time()
    if path is None:
        return ("No Route",checked ,t1-t0 )
    else:
        return (len(path) - 1, checked, t1-t0)

results = []
for name in mazes :
    maze = load_maze(name)
    print()
    print(f" {name} maze:")
    print_maze(maze)
    if is_valid_maze(maze):
        bfs_moves, bfs_checked, bfs_time = run(bfs, maze)
        dfs_moves, dfs_checked, dfs_time = run(dfs, maze)
        print(f"BFS: {bfs_moves} moves, {bfs_checked} states checked, time taken: {bfs_time:.4f} seconds")
        print(f"DFS: {dfs_moves} moves, {dfs_checked} states checked, time taken: {dfs_time:.4f} seconds")
        results.append((name, bfs_moves, bfs_checked, dfs_moves, dfs_checked))
    else:
        results.append((name, "Invalid", "  -  ", "  -  ", "  -  "))

print("\n-------Summary of results-------")
print("Maze | BFS Moves | BFS Checked | DFS Moves | DFS Checked")
for result in results:
    print(f"{result[0]} | {result[1]} | {result[2]} | {result[3]} | {result[4]}")