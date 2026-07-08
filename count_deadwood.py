# Bonus problem 122: Forks on the Gin Lane

def gin_rummy_deadwood(hand):
    ranks = ['ace', 'two', 'three', 'four', 'five', 'six', 'seven',
             'eight', 'nine', 'ten', 'jack', 'queen', 'king']
    rank_value = {r: i + 1 for i, r in enumerate(ranks)}
    # Deadwood points: ace=1, 2-9=face value, 10/jack/queen/king=10
    deadwood_points = {r: min(i + 1, 10) for i, r in enumerate(ranks)}
    suits = ['clubs', 'diamonds', 'hearts', 'spades']
    
    # Convert hand to (rank_index, suit) pairs
    cards = [(rank_value[r], s) for r, s in hand]
    
    # Try all possible ways to partition cards into melds and deadwood
    # A meld is either a set (3-4 same rank) or a run (3+ consecutive same suit)
    
    # Generate all possible melds from the hand
    from itertools import combinations
    
    def is_set(group):
        if len(group) < 3:
            return False
        rank = group[0][0]
        return all(c[0] == rank for c in group) and len(set(c[1] for c in group)) == len(group)
    
    def is_run(group):
        if len(group) < 3:
            return False
        suit = group[0][1]
        if not all(c[1] == suit for c in group):
            return False
        sorted_ranks = sorted(c[0] for c in group)
        for i in range(1, len(sorted_ranks)):
            if sorted_ranks[i] != sorted_ranks[i-1] + 1:
                return False
        return True
    
    def is_meld(group):
        return is_set(group) or is_run(group)
    
    # Find all possible melds
    all_melds = []
    for size in range(3, len(cards) + 1):
        for combo in combinations(range(len(cards)), size):
            group = [cards[i] for i in combo]
            if is_meld(group):
                all_melds.append(set(combo))
    
    # Now find the collection of non-overlapping melds that minimizes deadwood
    best = [sum(deadwood_points[hand[i][0]] for i in range(len(cards)))]
    
    def solve(meld_idx, used, current_deadwood):
        if current_deadwood < best[0]:
            best[0] = current_deadwood
        
        if meld_idx >= len(all_melds):
            return
        
        for m in range(meld_idx, len(all_melds)):
            meld = all_melds[m]
            if meld & used:
                continue
            meld_value = sum(deadwood_points[hand[i][0]] for i in meld)
            solve(m + 1, used | meld, current_deadwood - meld_value)
    
    total_deadwood = sum(deadwood_points[hand[i][0]] for i in range(len(cards)))
    solve(0, set(), total_deadwood)
    return best[0]

