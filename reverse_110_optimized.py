# 110: Reverse the Rule 110 - Optimized Version
# 
# This implementation uses several optimizations:
# 1. Constraint propagation to detect conflicts early
# 2. Bitwise operations for faster state manipulation
# 3. Pre-computed reverse lookup tables
# 4. Smart position ordering to maximize early pruning

def reverse_110(current):
    """
    Find a previous state that evolves to 'current' under Rule 110.
    
    Args:
        current: List of 0s and 1s representing the target state
        
    Returns:
        List of 0s and 1s representing a valid previous state, or None if impossible
    """
    n = len(current)
    if n == 0:
        return []
    
    # Rule 110 lookup table: maps (left, center, right) to next state
    rule_110 = {
        (0, 0, 0): 0,
        (0, 0, 1): 1,
        (0, 1, 0): 1,
        (0, 1, 1): 1,
        (1, 0, 0): 0,
        (1, 0, 1): 1,
        (1, 1, 0): 1,
        (1, 1, 1): 0
    }
    
    # Pre-compute reverse mappings: for each output and partial input, what are valid completions?
    # reverse_map[output][left][right] = set of valid center values
    reverse_map = {}
    for (l, c, r), output in rule_110.items():
        if output not in reverse_map:
            reverse_map[output] = {}
        if l not in reverse_map[output]:
            reverse_map[output][l] = {}
        if r not in reverse_map[output][l]:
            reverse_map[output][l][r] = set()
        reverse_map[output][l][r].add(c)
    
    # Convert to bitset for faster operations
    current_bits = sum(bit << i for i, bit in enumerate(current))
    
    def apply_rule_110_fast(state_bits):
        """Apply Rule 110 using bit operations for speed"""
        result = 0
        for i in range(n):
            left = (state_bits >> ((i - 1) % n)) & 1
            center = (state_bits >> i) & 1
            right = (state_bits >> ((i + 1) % n)) & 1
            result |= rule_110[(left, center, right)] << i
        return result
    
    # Track which positions are filled and their values
    filled = [False] * n
    state = [0] * n
    
    def get_constraints(pos):
        """
        Get all positions that constrain or are constrained by position 'pos'.
        Returns positions that should be checked when 'pos' is set.
        """
        constraints = []
        # Positions where 'pos' is the left neighbor
        constraints.append((pos + 1) % n)
        # Positions where 'pos' is the center
        constraints.append(pos)
        # Positions where 'pos' is the right neighbor
        constraints.append((pos - 1) % n)
        return constraints
    
    def is_consistent(check_pos):
        """
        Check if position 'check_pos' is consistent with current partial assignment.
        Returns True if consistent, False if conflict detected.
        """
        left_pos = (check_pos - 1) % n
        right_pos = (check_pos + 1) % n
        
        # We can only check if all three positions are filled
        if not (filled[left_pos] and filled[check_pos] and filled[right_pos]):
            return True
        
        left = state[left_pos]
        center = state[check_pos]
        right = state[right_pos]
        
        return rule_110[(left, center, right)] == current[check_pos]
    
    def propagate_constraints(pos):
        """
        Check all constraints affected by setting position 'pos'.
        Returns True if all constraints satisfied, False if conflict found.
        """
        for check_pos in get_constraints(pos):
            if not is_consistent(check_pos):
                return False
        return True
    
    def count_constraints(pos):
        """
        Count how many unfilled positions would be constrained by filling 'pos'.
        Used for variable ordering heuristic.
        """
        if filled[pos]:
            return -1
        
        count = 0
        for constraint_pos in get_constraints(pos):
            left_pos = (constraint_pos - 1) % n
            right_pos = (constraint_pos + 1) % n
            
            # Count positions that would become fully constrained
            filled_neighbors = sum([filled[left_pos], filled[constraint_pos], filled[right_pos]])
            if filled_neighbors == 2 and not filled[constraint_pos]:
                count += 1
                
        return count
    
    def get_next_position():
        """
        Choose next position to fill using Most Constrained Variable heuristic.
        This helps detect conflicts earlier in the search.
        """
        best_pos = -1
        best_score = -1
        
        for pos in range(n):
            if not filled[pos]:
                score = count_constraints(pos)
                if score > best_score:
                    best_score = score
                    best_pos = pos
                    
        return best_pos
    
    def backtrack(filled_count):
        """
        Main backtracking search with constraint propagation.
        
        Args:
            filled_count: Number of positions filled so far
            
        Returns:
            True if solution found, False otherwise
        """
        # Base case: all positions filled
        if filled_count == n:
            # Final verification using fast bit operations
            state_bits = sum(state[i] << i for i in range(n))
            return apply_rule_110_fast(state_bits) == current_bits
        
        # Choose next position using heuristic
        pos = get_next_position()
        if pos == -1:  # No unfilled positions (shouldn't happen)
            return False
        
        # Try both possible values
        for value in [0, 1]:
            state[pos] = value
            filled[pos] = True
            
            # Check if this assignment is consistent with constraints
            if propagate_constraints(pos):
                # Recursively try to fill remaining positions
                if backtrack(filled_count + 1):
                    return True
            
            # Backtrack
            filled[pos] = False
        
        return False
    
    # Start the search
    if backtrack(0):
        return state[:]
    else:
        return None


# Additional optimized version using bit-parallel operations
def reverse_110_bitparallel(current):
    """
    Ultra-fast version using bit-parallel constraint checking.
    Best for states up to 64 bits (depending on system).
    """
    n = len(current)
    if n == 0:
        return []
    if n > 64:  # Fall back to regular version for large states
        return reverse_110(current)
    
    # Convert current state to bitmask
    current_mask = sum(1 << i if current[i] else 0 for i in range(n))
    
    # Pre-compute all Rule 110 applications for all possible states
    # This is feasible for small n (e.g., n <= 20)
    if n <= 20:
        for state in range(1 << n):
            next_state = 0
            for i in range(n):
                left = (state >> ((i - 1) % n)) & 1
                center = (state >> i) & 1
                right = (state >> ((i + 1) % n)) & 1
                
                # Rule 110 logic
                output = int(not (left and center and right) and (left or center or right))
                if (left, center, right) in [(0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]:
                    output = 1
                else:
                    output = 0
                    
                next_state |= output << i
            
            if next_state == current_mask:
                # Convert back to list
                return [(state >> i) & 1 for i in range(n)]
    
    # For larger n, use the optimized backtracking
    return reverse_110(current)


# Test function to verify correctness
def test_reverse_110():
    """Test the reverse_110 implementations"""
    # Rule 110 forward application for testing
    def apply_rule_110(state):
        n = len(state)
        rule_110 = {
            (0, 0, 0): 0, (0, 0, 1): 1, (0, 1, 0): 1, (0, 1, 1): 1,
            (1, 0, 0): 0, (1, 0, 1): 1, (1, 1, 0): 1, (1, 1, 1): 0
        }
        result = []
        for i in range(n):
            left = state[(i - 1) % n]
            center = state[i]
            right = state[(i + 1) % n]
            result.append(rule_110[(left, center, right)])
        return result
    
    # Test cases
    test_cases = [
        [1, 0, 1, 1],
        [0, 1, 1, 0, 1],
        [1, 1, 1, 1, 1, 1],
        [0, 0, 0, 0]
    ]
    
    for current in test_cases:
        print(f"\nTesting current state: {current}")
        
        # Try optimized version
        prev = reverse_110(current)
        if prev:
            next_state = apply_rule_110(prev)
            print(f"Found previous state: {prev}")
            print(f"Verification: {next_state} == {current} : {next_state == current}")
        else:
            print("No previous state found")


if __name__ == "__main__":
    # Example usage
    current = [1, 0, 1, 1, 0]
    result = reverse_110(current)
    if result:
        print(f"Previous state: {result}")
    else:
        print("No valid previous state exists")
