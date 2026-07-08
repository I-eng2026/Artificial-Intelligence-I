# 114: Stepping stones - Optimized Version
#
# This implementation uses several optimizations:
# 1. Sum-indexed position sets for O(1) lookup of valid positions
# 2. Dedicated sum array updated incrementally (no board re-reading)
# 3. Pre-computed neighbor relationships
# 4. Early termination when no valid positions exist
# 5. Correct update ordering to avoid double-counting bugs

from typing import List, Tuple
from collections import defaultdict

def stepping_stones(n: int, ones: List[Tuple[int, int]]) -> int:
    """
    Find the highest numbered stone in the longest sequence that can be placed.

    Rules:
    - Stones are placed in order starting from 2
    - Stone k can only be placed where neighboring stones sum to k
    - Initial board has some positions filled with stone 1

    Args:
        n: Size of the n×n board
        ones: List of (row, col) positions containing stone 1

    Returns:
        Highest stone number that can be placed in sequence
    """
    # Pre-compute neighbors for each position
    neighbors_cache = {}
    for r in range(n):
        for c in range(n):
            neighbors = []
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n:
                        neighbors.append((nr, nc))
            neighbors_cache[(r, c)] = neighbors

    # Initialize board state
    board = {}  # (row, col) -> stone number
    for pos in ones:
        board[pos] = 1

    # Dedicated sum tracking: for each empty position, its current neighbor sum.
    # This is the single source of truth, never derived from board during updates.
    cell_sum = {}
    for r in range(n):
        for c in range(n):
            pos = (r, c)
            if pos not in board:
                s = 0
                for npos in neighbors_cache[pos]:
                    if npos in board:
                        s += board[npos]
                cell_sum[pos] = s

    # Sum-indexed position sets: sum_value -> set of empty positions with that sum
    positions_by_sum = defaultdict(set)
    for pos, s in cell_sum.items():
        if s > 0:
            positions_by_sum[s].add(pos)

    def place_stone(pos, k):
        """
        Place stone k at pos. Update cell_sum and positions_by_sum for
        all empty neighbors of pos. Also remove pos from tracking.
        """
        # Remove pos from its current sum bucket (it's no longer empty)
        old_sum = cell_sum[pos]
        if old_sum in positions_by_sum:
            positions_by_sum[old_sum].discard(pos)
        del cell_sum[pos]

        # Place on board
        board[pos] = k

        # Update all empty neighbors: their sum increases by k
        for npos in neighbors_cache[pos]:
            if npos in cell_sum:  # npos is empty
                old_s = cell_sum[npos]
                new_s = old_s + k

                # Move from old bucket to new bucket
                if old_s in positions_by_sum:
                    positions_by_sum[old_s].discard(npos)
                positions_by_sum[new_s].add(npos)

                cell_sum[npos] = new_s

    def remove_stone(pos, k):
        """
        Remove stone k from pos. Restore cell_sum and positions_by_sum
        for all empty neighbors of pos. Also restore pos to tracking.
        """
        # Remove from board
        del board[pos]

        # Update all empty neighbors: their sum decreases by k
        for npos in neighbors_cache[pos]:
            if npos in cell_sum:  # npos is empty
                old_s = cell_sum[npos]
                new_s = old_s - k

                # Move from old bucket to new bucket
                if old_s in positions_by_sum:
                    positions_by_sum[old_s].discard(npos)
                if new_s > 0:
                    positions_by_sum[new_s].add(npos)

                cell_sum[npos] = new_s

        # Restore pos as empty: recalculate its sum from current board
        s = 0
        for npos in neighbors_cache[pos]:
            if npos in board:
                s += board[npos]
        cell_sum[pos] = s
        if s > 0:
            positions_by_sum[s].add(pos)

    def backtrack(k):
        """
        Try to place stone k and continue recursively.

        Args:
            k: Stone number to place

        Returns:
            Highest stone number achieved
        """
        # Check if we have any valid positions for stone k
        if k not in positions_by_sum or not positions_by_sum[k]:
            return k - 1

        best = k - 1

        # Copy the set since place/remove will modify it
        valid_positions = list(positions_by_sum[k])

        for pos in valid_positions:
            # Verify position is still valid (earlier iterations may have changed sums)
            if pos not in cell_sum or cell_sum[pos] != k:
                continue

            # Place stone k
            place_stone(pos, k)

            # Recursively try to place next stone
            result = backtrack(k + 1)
            best = max(best, result)

            # Backtrack
            remove_stone(pos, k)

        return best

    # Start placing from stone 2
    return backtrack(2)
