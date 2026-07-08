
# 108: Painted into a Corner - Optimized Version
#
# This implementation uses several optimizations:
# 1. Forced move detection to identify corners with only one optimal choice
# 2. Intelligent corner selection based on constraint levels
# 3. Efficient state representation using bitsets
# 4. Better pruning with theoretical lower bounds
# 5. Memoization of subproblems when feasible

def cut_corners(points):
    """
    Find minimum number of points to remove to eliminate all corners.
    
    A corner is formed by three points: (x, y), (x, y+h), (x+h, y) for some h > 0.
    
    Args:
        points: List of (x, y) tuples sorted by x-coordinates, ties by y-coordinates
        
    Returns:
        Minimum number of points to remove
    """
    n = len(points)
    if n < 3:
        return 0
    
    # Create point index mapping for O(1) lookups
    point_to_idx = {p: i for i, p in enumerate(points)}
    
    # Find all corners efficiently
    corners = []
    for i, (x, y) in enumerate(points):
        # For each point as potential corner tip, find all valid h values
        h_candidates = []
        
        # Find all points with same x and greater y
        for j in range(i + 1, n):
            if points[j][0] > x:
                break  # Points are sorted by x
            if points[j][0] == x and points[j][1] > y:
                h_candidates.append(points[j][1] - y)
        
        # Check which h values form valid corners
        for h in h_candidates:
            wing_point = (x + h, y)
            if wing_point in point_to_idx:
                j = point_to_idx[(x, y + h)]
                k = point_to_idx[wing_point]
                corners.append((i, j, k))
    
    if not corners:
        return 0
    
    # Build point-to-corners mapping
    point_to_corners = [set() for _ in range(n)]
    for corner_idx, (i, j, k) in enumerate(corners):
        point_to_corners[i].add(corner_idx)
        point_to_corners[j].add(corner_idx)
        point_to_corners[k].add(corner_idx)
    
    # Calculate sharing statistics for each point
    point_importance = [len(point_to_corners[i]) for i in range(n)]
    
    # Convert to bitset representation for efficient state tracking
    # Each bit represents whether a corner is still active
    all_corners_mask = (1 << len(corners)) - 1
    
    # Memoization cache for small instances
    memo = {}
    
    def calculate_lower_bound(active_corners_mask, removed_mask):
        """
        Calculate theoretical minimum points needed based on remaining corners.
        Uses the fact that each point can eliminate at most point_importance[i] corners.
        """
        remaining_corners = bin(active_corners_mask).count('1')
        if remaining_corners == 0:
            return 0
        
        # Greedy estimate: use points with highest importance
        available_importance = []
        for i in range(n):
            if not (removed_mask & (1 << i)):
                importance = 0
                for corner_idx in point_to_corners[i]:
                    if active_corners_mask & (1 << corner_idx):
                        importance += 1
                if importance > 0:
                    available_importance.append(importance)
        
        available_importance.sort(reverse=True)
        points_needed = 0
        corners_covered = 0
        
        for imp in available_importance:
            points_needed += 1
            corners_covered += imp
            if corners_covered >= remaining_corners:
                break
        
        return points_needed
    
    def find_forced_moves(active_corners_mask, removed_mask):
        """
        Identify corners where only one choice is optimal.
        Returns list of (corner_idx, point_idx) pairs for forced moves.
        """
        forced = []
        
        for corner_idx, (i, j, k) in enumerate(corners):
            if not (active_corners_mask & (1 << corner_idx)):
                continue
            
            # Count how many points of this corner are shared with other active corners
            points_and_sharing = []
            for p in (i, j, k):
                if removed_mask & (1 << p):
                    continue
                    
                shared_count = 0
                for other_corner_idx in point_to_corners[p]:
                    if other_corner_idx != corner_idx and (active_corners_mask & (1 << other_corner_idx)):
                        shared_count += 1
                
                points_and_sharing.append((p, shared_count))
            
            # If only one point is shared with others, it's a forced move
            shared_points = [(p, s) for p, s in points_and_sharing if s > 0]
            if len(shared_points) == 1:
                forced.append((corner_idx, shared_points[0][0]))
        
        return forced
    
    def solve_recursive(active_corners_mask, removed_mask, depth, best_so_far):
        """
        Main recursive solver with optimizations.
        
        Args:
            active_corners_mask: Bitset of which corners are still active
            removed_mask: Bitset of which points have been removed
            depth: Current recursion depth (number of points removed)
            best_so_far: Best solution found so far
            
        Returns:
            Minimum points needed from this state
        """
        # Base case: no active corners
        if active_corners_mask == 0:
            return depth
        
        # Pruning: check lower bound
        lower_bound = depth + calculate_lower_bound(active_corners_mask, removed_mask)
        if lower_bound >= best_so_far:
            return best_so_far
        
        # Check memoization for small states
        if len(corners) <= 20:  # Only memoize for small instances
            state_key = (active_corners_mask, removed_mask)
            if state_key in memo:
                return depth + memo[state_key]
        
        # Process forced moves first
        forced_moves = find_forced_moves(active_corners_mask, removed_mask)
        if forced_moves:
            # Apply all forced moves at once
            new_active = active_corners_mask
            new_removed = removed_mask
            points_removed = 0
            
            for corner_idx, point_idx in forced_moves:
                if not (new_removed & (1 << point_idx)):
                    new_removed |= (1 << point_idx)
                    points_removed += 1
                    
                    # Deactivate all corners containing this point
                    for affected_corner in point_to_corners[point_idx]:
                        new_active &= ~(1 << affected_corner)
            
            result = solve_recursive(new_active, new_removed, depth + points_removed, best_so_far)
            
            if len(corners) <= 20:
                memo[state_key] = result - depth
            
            return result
        
        # Choose corner with most constraints (fewest remaining choices)
        best_corner = None
        min_choices = 4  # Maximum is 3
        
        for corner_idx, (i, j, k) in enumerate(corners):
            if not (active_corners_mask & (1 << corner_idx)):
                continue
            
            choices = sum(1 for p in (i, j, k) if not (removed_mask & (1 << p)))
            if choices < min_choices:
                min_choices = choices
                best_corner = corner_idx
                if choices == 1:  # Can't get better than this
                    break
        
        if best_corner is None:
            return best_so_far
        
        # Try each point in the selected corner
        i, j, k = corners[best_corner]
        best_result = best_so_far
        
        # Order points by their importance (number of corners they belong to)
        points_by_importance = []
        for p in (i, j, k):
            if not (removed_mask & (1 << p)):
                importance = sum(1 for c_idx in point_to_corners[p] 
                               if active_corners_mask & (1 << c_idx))
                points_by_importance.append((importance, p))
        
        points_by_importance.sort(reverse=True)
        
        for _, p in points_by_importance:
            # Remove point p
            new_removed = removed_mask | (1 << p)
            
            # Deactivate all corners containing point p
            new_active = active_corners_mask
            for affected_corner in point_to_corners[p]:
                new_active &= ~(1 << affected_corner)
            
            result = solve_recursive(new_active, new_removed, depth + 1, best_result)
            best_result = min(best_result, result)
        
        if len(corners) <= 20:
            memo[state_key] = best_result - depth
        
        return best_result
    
    # Initial solve
    result = solve_recursive(all_corners_mask, 0, 0, n)
    return result


# Alternative implementation using network flow reduction (for specific cases)
def cut_corners_flow(points):
    """
    Alternative approach using minimum vertex cover reduction.
    Works well when corners share many points.
    """
    # This would require a max-flow solver, omitted for brevity
    # The idea is to model as a hypergraph vertex cover problem
    pass


# Test function
def test_cut_corners():
    """Test the optimized implementation"""
    test_cases = [
        ([(2, 2), (2, 5), (6, 2)], 0),
        ([(2, 2), (2, 5), (5, 2)], 1),
        ([(1, 0), (1, 3), (1, 4), (2, 0), (2, 2), (2, 3), (4, 0), (5, 0)], 3),
        ([(x, y) for x in range(5) for y in range(5)], 8)
    ]
    
    for points, expected in test_cases:
        result = cut_corners(points)
        print(f"Points: {len(points)}, Expected: {expected}, Got: {result}, {'✓' if result == expected else '✗'}")


if __name__ == "__main__":
    test_cut_corners()
