# Maze Solver with BFS and DFS

## Project Overview

How does a computer find its way through a maze?

For my CS 313E term project, I built a Python program that reads a maze from a text file, finds a path from start to end using either breadth-first search (BFS) or depth-first search (DFS), and shows the solved path in the terminal and as a color plot.

The project was a way to see how two classic search algorithms explore the same problem very differently.

---

## Objective

Build a maze solver that can compare two search strategies on the same maze.

### Key Questions

1. How do BFS and DFS explore a maze differently?
2. Which one finds the shortest path?
3. How should the program handle a maze with no solution?

---

## Maze Format

Mazes are plain text files:

* `#` is a wall
* A space is an open path
* `S` is the start
* `E` is the end

Two example mazes are included in `mazes/`. One can be solved, and one has no possible path.

---

## Tools Used

* Python
* NumPy
* Matplotlib

---

## Methodology

### 1. Reading the Maze

The program reads the text file into a grid and finds the start and end points.

### 2. Breadth-First Search

BFS explores the maze one step at a time in every direction, using a queue. Because it checks all paths of the same length before going further, it always finds the shortest path.

### 3. Depth-First Search

DFS follows one path as far as it can before backing up, using recursion. It finds a path, but not always the shortest one.

### 4. Marking the Path

Both searches record where each cell was reached from, so the program can trace back from the end to the start and mark the path with `*`.

### 5. Visualization

The solved maze can be shown as a color plot, with walls in dark gray, the start in blue, the end in red, and the path in purple.

---

## Key Findings

### Finding 1: BFS Finds the Shortest Path

On the example maze, BFS found the most direct route, with 21 cells between the start and the end.

### Finding 2: DFS Can Take the Long Way

DFS also found a valid path on the same maze, but it was 25 cells long, because DFS commits to one direction before trying others.

### Finding 3: Handling Unsolvable Mazes Matters

When the end is walled off, both searches finish without reaching it, and the program reports "No path found" instead of failing.

---

## Example Output

![BFS solution](visuals/bfs_solution.png)

---

## Project Structure

```text
cs313e-maze-solver/
│
├── README.md
├── maze_solver.py
│
├── mazes/
│   ├── maze_example.txt
│   └── maze_no_path.txt
│
└── visuals/
    └── bfs_solution.png
```

---

## Running the Project

```bash
pip install numpy matplotlib
python maze_solver.py
```

Enter the maze file name (for example `mazes/maze_example.txt`), then choose 1 for BFS or 2 for DFS.

---

## Future Improvements

* Add A* search and compare all three
* Count how many cells each algorithm explores
* Animate the search as it runs

---

## Author

Ananya Ramachandran Kamalakannan, term project for **CS 313E Elements of Software Design**, The University of Texas at Austin.
