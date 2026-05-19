# Algorithms in Python

A university assignment project that contains different algorithm examples implemented in Python.

## Small Explanation

This project demonstrates several Artificial Intelligence and algorithm concepts using Python. It includes search algorithms, greedy search, graph traversal, uniform cost search, and genetic algorithm examples for different problem types such as puzzle solving, DNA alignment, job scheduling, portfolio optimization, neuroevolution, and the traveling salesman problem.

## Topics Included

- A* Search
- A* 8-Puzzle Solver
- Breadth First Search (BFS)
- Uniform Cost Search (UCS)
- Greedy Maze Navigation
- Genetic Algorithm examples
  - DNA sequence alignment
  - Job scheduling
  - Neuroevolution
  - Portfolio enhancement
  - Traveling Salesman Problem

## Project Structure

```text
algorithm in py/
│
├── Astar search/
│   ├── AstarPuzzle.py
│   └── AStarsearch.py
│
├── ds python/
│   ├── bfs.py
│   └── ucs.py
│
├── genatic algorithm/
│   ├── DNA_Sequence_alignment/
│   │   └── DNA.py
│   ├── job_schduling/
│   │   └── job_sch_code.py
│   ├── Neuroevolution/
│   │   └── ENN.py
│   ├── portfolio_enhance/
│   │   └── port.py
│   └── travel_salesman/
│       └── TSP.py
│
└── Greedy/
    └── maze navigation by Greedy search.py
```

## Requirements

Some files use only standard Python libraries, while others require NumPy.

Install NumPy if needed:

```bash
pip install numpy
```

## How to Run

Open the project folder and run any Python file.

Example:

```bash
python "Astar search/AStarsearch.py"
```

Another example:

```bash
python "Greedy/maze navigation by Greedy search.py"
```

## Purpose

The purpose of this project is to practice algorithm implementation in Python and understand how different search and optimization techniques solve different types of problems.
