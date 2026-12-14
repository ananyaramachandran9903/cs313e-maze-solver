"""
CS313E Term Project
Maze Solver using BFS, DFS
Author: Ananya Ramachandran Kamalakannan

"""

from collections import deque
import matplotlib.pyplot as plt
import numpy as np


def read_maze(filename):
    maze = []
    with open(filename, 'r') as f:
        for line in f:
            line = line.rstrip('\n')
            if line:
                maze.append(list(line))

    return maze


def find_points(maze):
    start = end = None
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == 'S':
                start = (i, j)
            elif maze[i][j] == 'E':
                end = (i, j)
    return start, end


def get_neighbors(pos, maze):
    i, j = pos
    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for di, dj in moves:
        ni, nj = i + di, j + dj
        if 0 <= ni < len(maze) and 0 <= nj < len(maze[0]):
            if maze[ni][nj] != '#':
                yield (ni, nj)


def bfs(maze, start, end):
    q = deque([start])
    visited = {start: None}
    while q:
        cur = q.popleft()
        if cur == end:
            break
        for n in get_neighbors(cur, maze):
            if n not in visited:
                visited[n] = cur
                q.append(n)
    return visited


def dfs(maze, start, end, visited=None):
    if visited is None:
        visited = {start: None}
    if start == end:
        return visited
    for n in get_neighbors(start, maze):
        if n not in visited:
            visited[n] = start
            found = dfs(maze, n, end, visited)
            if found:
                return found
    return None


def mark_path(maze, visited, start, end):
    if end not in visited:
        return
    cur = end
    while cur != start:
        i, j = cur
        if maze[i][j] not in ('S', 'E'):
            maze[i][j] = "*"
        cur = visited[cur]


def print_maze(maze):
    for row in maze:
        print(' '.join(row))


def show_maze(maze):
    color_map = {
        '#': (0.2, 0.2, 0.2),
        ' ': (1.0, 1.0, 0.8),
        'S': (0.2, 0.4, 0.9),
        'E': (0.9, 0.2, 0.2),
        '*': (0.6, 0.2, 0.6),
    }

    rows = len(maze)
    cols = len(maze[0])
    grid = np.zeros((rows, cols, 3))

    for i in range(rows):
        for j in range(cols):
            grid[i, j] = color_map.get(maze[i][j], (1, 1, 1))

    plt.imshow(grid)
    plt.axis('off')
    plt.show()


def main():
    fname = input("Enter maze file name:")
    maze = read_maze(fname)
    start, end = find_points(maze)
    if not start or not end:
        print("Missing S or E.")
        return

    print("Choose algorithm: 1 for BFS, 2 for DFS")
    choice = input(">")

    if choice == "1":
        visited = bfs(maze, start, end)
    else:
        visited = dfs(maze, start, end)

    if visited and end in visited:
        mark_path(maze, visited, start, end)
        print("\nSolved Maze:")
        print_maze(maze)
        show = input("Show visualisation? (y/n):")
        if show.strip().lower() == 'y':
            show_maze(maze)
    else:
        print("No path found")


if __name__ == "__main__":
    main()
