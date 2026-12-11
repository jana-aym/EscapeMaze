# S = starting point , E = exit point , K = key , # = wall , . = path
mazes = {
    "Easy": [
        "S.##.",
        ".#.##",
        ".K.#.",
        "...#.",
        "#...E",
    ],
    "Medium": [
        "S..#...",
        ".#.#.#.",
        ".#...##",
        ".###.#K",
        ".....#.",
        "#.#.##.",
        "..#...E",
    ],
    "Hard": [
        "S.#.....",
        ".#..###.",
        "...###..",
        ".##....#",
        ".#..###K",
        "..#.....",
        "#..#.###",
        "##.....E",
    ],
    "Locked": [
        "S..#...",
        ".#.#.#.",
        ".#...##",
        ".###.#K",
        ".....##",
        "#.#.##.",
        "..#...E",
    ],
    "Bad": [
        "S..#..K",
        ".#.#.#.",
        ".#...##",
        ".###.#K",
        ".....#.",
        "#.#.##.",
        "..#...E",
    ],
}
def load_maze(difficulty):
    return [list(row) for row in mazes[difficulty]] #convert each row string into a list of characters

def print_maze(maze):
    for row in maze:
        print(''.join(row)) #join the list of characters back into a string for printing

def find_symbol(maze, symbol): #search for the symbol in the maze and return its coordinates
    for r in range(len(maze)):
        for c in range(len(maze[r])):
            if maze[r][c] == symbol:
                return r,c

#up = -1,0 , down = 1,0 , left = 0,-1 , right = 0,1
def is_valid_move(maze, pos, dr, dc): #check if the move is valid (not a wall and within bounds)
    r, c = pos
    nr = r + dr
    nc = c + dc
    if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and maze[nr][nc] != '#': # check first the new row inside rows bounds ,then check new column bounds ,finally walls
        return True
    return False

def is_valid_maze(maze): #check if the maze has exactly one S, one K, and one E
    count_s = 0
    count_k = 0
    count_e = 0
    for r in maze :
        for c in r :
            if c == "S":
                count_s += 1
            elif c == "K":
                count_k += 1
            elif c == "E":
                count_e += 1
    if count_s == 1 and count_k == 1 and count_e == 1:
        print(f"Valid maze: S={count_s}, K={count_k}, E={count_e}")
        return True
    else:
        print(f"Invalid maze: S={count_s}, K={count_k}, E={count_e}")
        return False

def get_children(maze, state): 
    r, c, has_key = state
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)] #valid moves
    result = [] #possible children
    for dr, dc in moves:
        if is_valid_move(maze, (r, c), dr, dc):
            nr = r + dr
            nc = c + dc
            new_has_key = has_key or maze[nr][nc] == 'K' #new_has_key (boolean) is true if player has key or if the new position is a key
            result.append((nr, nc, new_has_key))
    return result