from collections import deque
from maze import load_maze, print_maze, find_symbol, is_valid_move, is_valid_maze ,get_children

def get_solution_path(parent, goal_state):
    path = []
    state = goal_state
    while state is not None:
        path.append(state)
        state = parent[state]
    path.reverse()
    return path

def bfs(maze, start):
    queue = deque([start])
    visited = set([start])
    parent = {start: None}
    checked = 0
    while queue:
        state = queue.popleft()
        checked += 1
        r, c, has_key = state
        if maze[r][c] == 'E' and has_key:
            return get_solution_path(parent, state), checked
        for child in get_children(maze, state):
            if child not in visited:
                visited.add(child)
                parent[child] = state
                queue.append(child)
    return None, checked

def dfs(maze, start):
    stack = [start]
    visited = set([start])
    parent = {start: None}
    checked = 0
    while stack:
        state = stack.pop()
        checked += 1
        r, c, has_key = state
        if maze[r][c] == 'E' and has_key:
            return get_solution_path(parent, state), checked
        for child in get_children(maze, state):
            if child not in visited:
                visited.add(child)
                parent[child] = state
                stack.append(child)
    return None, checked

