# 114: Stepping stones

def stepping_stones(n, ones):
    # Initialize board with stones
    board = {}  # (row, col) -> stone number
    for pos in ones:
        board[pos] = 1
    
    def get_neighbors(r, c):
        """Get all valid neighbors of a position"""
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n:
                    neighbors.append((nr, nc))
        return neighbors
    
    def get_sum(r, c):
        """Get sum of neighboring stones"""
        total = 0
        for neighbor in get_neighbors(r, c):
            if neighbor in board:
                total += board[neighbor]
        return total
    
    def backtrack(k):
        """Try to place stone k and continue"""
        best = k - 1  # Best we've achieved so far
        
        # Try each empty position
        for r in range(n):
            for c in range(n):
                if (r, c) in board:
                    continue
                
                # Check if sum of neighbors equals k
                if get_sum(r, c) == k:
                    # Place stone k here
                    board[(r, c)] = k
                    
                    # Try to continue
                    result = backtrack(k + 1)
                    best = max(best, result)
                    
                    # Backtrack
                    del board[(r, c)]
        
        return best
    
    return backtrack(2)


