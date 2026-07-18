# Artificial Intelligence I

**CCPS 721 -- Toronto Metropolitan University**

A collection of algorithmic problem solutions demonstrating core AI techniques including backtracking search, constraint satisfaction, recursion, and iterative deepening. Solutions are implemented in Python and Prolog, covering combinatorial optimization, cellular automata, and classical logic problems.

## Technologies

- **Python** -- backtracking, memoization (`@lru_cache`), bitmask state representation, BFS/DFS search
- **Prolog** -- recursive logic programming for constraint-based problems

## Problem Solutions

### Python

| Problem | Technique | Optimized |
|---------|-----------|-----------|
| **Cut Corners** | Backtracking with pruning | Yes |
| **Stepping Stones** | Combinatorial search | Yes |
| **Reverse 110** | Constraint propagation (Rule 110 cellular automaton) | Yes |
| **Wordomino** | Backtracking with constraint checking | Yes |
| **Count Morse** | Recursive enumeration | Yes |
| **Count Deadwood** | Combinatorial evaluation | Yes |

Each problem includes a standalone script, an optimized variant with improved time/space complexity, and test data files.

### Prolog

| Problem | Description |
|---------|-------------|
| **Josephus Problem** | Elimination circle simulation |
| **Bulgarian Solitaire** | Partition convergence |
| **Domino Cycle** | Cycle detection in domino chains |
| **Taxi Zum Zum** | Grid-based movement simulation |
| **Riffle Shuffle** | Perfect riffle shuffle modeling |
| **Three Summers** | Three-sum variant |
| **Only Odd Digits** | Digit constraint checking |

## Project Structure

```
Artificial-Intelligence-I/
  solutions.py                    # All Python solutions in one file
  python_lab_report.txt           # Optimization report with bug analysis
  *.py                            # Individual problem solutions
  *_optimized.py                  # Optimized variants
  *.txt                           # Test data files
  *.pl                            # Prolog solutions
```

## Running

```bash
# Python solutions (no dependencies beyond standard library)
python cut_corners.py

# Run with custom test data
python stepping_stones.py < stepping_stones.txt

# Prolog solutions (requires a Prolog interpreter, e.g., SWI-Prolog)
swipl -l josephus.pl -g "josephus(7,3,J), halt."
```
