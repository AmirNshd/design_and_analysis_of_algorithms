# 📘 Design and Analysis of Algorithms Projects

**Course:** Design and Analysis of Algorithms

**Status:** Complete

**Instructor:** Gr. Reza Ghanbari

This repository contains two Python projects focused on algorithm design and problem solving. One project implements a grid-based treasure hunt solver that compares greedy and dynamic programming strategies, while the other builds an interactive Wordle-style word solver using constraint updates and backtracking-based candidate generation.

---

## 📂 Project Overview

| Project                   | Concept                               | Description                                                                                                                                |
| ------------------------- | ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| **1. Alex Treasure Hunt** | Greedy Search & Dynamic Programming   | A grid-based treasure hunt problem where the agent navigates through gold, bandit, and blocked cells while comparing greedy and DP routes. |
| **2. Wordle Solver**      | Backtracking & Constraint Propagation | An interactive 4-letter Wordle helper that narrows possible answers using symbol-based feedback and generates legal next guesses.          |

---

## 1️⃣ Alex Treasure Hunt

**Location:** `/Alex treasure hunt`

This project models a treasure-hunt environment on a rectangular grid. Each cell can represent gold, a bandit, or a blocked location, and the program evaluates routes using both a greedy strategy and a dynamic programming approach. The final output compares the discovered paths and displays the grid with the selected route markings.

### Key Components

* **Grid Representation:** Reads a grid from user input, where digits represent gold cells, `X` represents blocked cells, and other entries represent bandits.
* **Greedy Path Search:** Chooses locally attractive moves based on current coin totals and robber state.
* **Dynamic Programming Route Calculation:** Computes an optimal path by propagating reachable states across the grid.
* **Path Visualization:** Uses colored output to distinguish greedy and DP paths on the grid.

### 💻 How to Run

```bash
python main.py
```

Run the command inside the `Alex treasure hunt` directory.

*Note: The program expects grid input from the console. Enter each row as space-separated values, then press Enter on an empty line to finish.*

### Dependencies

```bash
pip install -r req.txt
```

---

## 2️⃣ Wordle Solver

**Location:** `/Wordle Solver`

This project is an interactive solver for a 4-letter word game with unique letters. It starts from a random target word and gradually refines candidate letters in each slot using user feedback symbols. The solver maintains slot-level constraints, eliminates impossible letters, and generates the next legal guess from the remaining possibilities.

### Key Components

* **Word Generation:** Creates a random 4-letter word with unique letters.
* **Slot Constraint Tracking:** Maintains possible letters for each position in the word.
* **Feedback Handling:** Updates the search space using `-`, `=`, and `+` feedback symbols.
* **Next Guess Generation:** Produces legal candidate words from the current slot constraints.
* **Backtracking Logic:** Includes a classic backtracking approach documented in the explanation PDF.

### 💻 How to Run

```bash
python WordleSolver.py
```

Run the command inside the `Wordle Solver` directory.

*Note: The program will ask for feedback symbols after each guess. Use `-` for a wrong letter, `=` for a correct letter in the correct position, and `+` for a correct letter in the wrong position.*

---

## 🛠 Tech Stack

* **Language:** Python 3.x
* **Libraries:** `random`, `string`, `termcolor`
* **Approach:** Core algorithms are implemented directly in Python to demonstrate search, constraint handling, and decision-making logic.

---

## 📚 Topics Covered

* Greedy Search
* Dynamic Programming
* Grid-Based Pathfinding
* Constraint Propagation
* Backtracking
* Candidate Generation
* Interactive Algorithm Design

---

## 📅 Date

**June 2024 (Khordad 1402)**
