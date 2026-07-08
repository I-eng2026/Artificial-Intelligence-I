# 108: Painted into a Corner

def cut_corners(points):
    n = len(points)
    point_set = {p: i for i, p in enumerate(points)}
    
    # Find all corners: (x, y), (x, y+h), (x+h, y) for h > 0
    corners = []
    for i, (x, y) in enumerate(points):
        # This point is the tip of a corner
        # Look for all h > 0 such that (x, y+h) and (x+h, y) exist
        for j, (x2, y2) in enumerate(points):
            if x2 == x and y2 > y:
                h = y2 - y
                wing2 = (x + h, y)
                if wing2 in point_set:
                    k = point_set[wing2]
                    corners.append((i, j, k))
    
    if not corners:
        return 0
    
    # For each point, track which corners it belongs to
    point_to_corners = {}
    for ci, (i, j, k) in enumerate(corners):
        for p in (i, j, k):
            if p not in point_to_corners:
                point_to_corners[p] = set()
            point_to_corners[p].add(ci)
    
    removed = set()
    best = [n]  # worst case
    
    def solve(depth):
        # Find first corner with all three points intact
        active_corner = None
        for ci, (i, j, k) in enumerate(corners):
            if i not in removed and j not in removed and k not in removed:
                active_corner = ci
                break
        
        if active_corner is None:
            if depth < best[0]:
                best[0] = depth
            return
        
        if depth >= best[0] - 1:
            return
        
        i, j, k = corners[active_corner]
        
        # Try removing each of the three points
        for p in (i, j, k):
            removed.add(p)
            solve(depth + 1)
            removed.remove(p)
    
    solve(0)
    return best[0]



