# Bonus problem 122: Forks on the Gin Lane - Optimized Version
#
# This implementation uses several optimizations:
# 1. Direct meld enumeration instead of brute-force combination testing
# 2. Bitmask representation for O(1) overlap checking
# 3. Pre-computed deadwood values per card and per meld
# 4. Efficient pruning with bitwise operations
# 5. Meld ordering to maximize early pruning

from typing import List, Tuple
from collections import defaultdict

def count_deadwood_optimized(hand: List[Tuple[str, str]]) -> int:
    """
    Calculate minimum deadwood points in a gin rummy hand.
    
    Cards are arranged optimally into sets (3-4 same rank) and
    runs (3+ consecutive same suit). Remaining cards are deadwood.
    Ace is always low (value 1), face cards are 10 points.
    
    Args:
        hand: List of (rank, suit) tuples, sorted by rank
        
    Returns:
        Minimum deadwood points achievable
    """
    ranks = ['ace', 'two', 'three', 'four', 'five', 'six', 'seven',
             'eight', 'nine', 'ten', 'jack', 'queen', 'king']
    rank_to_idx = {r: i for i, r in enumerate(ranks)}
    
    # Deadwood points: ace=1, 2-9=face value, 10/J/Q/K=10
    deadwood_values = {r: min(i + 1, 10) for i, r in enumerate(ranks)}
    
    n = len(hand)
    
    # Pre-compute deadwood points for each card
    card_deadwood = [deadwood_values[hand[i][0]] for i in range(n)]
    
    # Total deadwood if no melds are formed
    total_deadwood = sum(card_deadwood)
    
    # Convert hand to (rank_index, suit) for easier manipulation
    cards = [(rank_to_idx[r], s) for r, s in hand]
    
    # Build index structures for direct meld enumeration
    # Group cards by rank (for sets)
    by_rank = defaultdict(list)
    for i, (rank_idx, suit) in enumerate(cards):
        by_rank[rank_idx].append(i)
    
    # Group cards by suit, sorted by rank (for runs)
    by_suit = defaultdict(list)
    for i, (rank_idx, suit) in enumerate(cards):
        by_suit[suit].append((rank_idx, i))
    for suit in by_suit:
        by_suit[suit].sort()
    
    # Enumerate all valid melds directly
    all_melds = []        # List of bitmasks representing each meld
    meld_values = []      # Deadwood value saved by each meld
    
    # Enumerate sets: 3 or 4 cards of the same rank
    for rank_idx, card_indices in by_rank.items():
        if len(card_indices) >= 3:
            # Sets of size 3: try all combinations of 3 from available cards
            if len(card_indices) == 3:
                mask = 0
                value = 0
                for i in card_indices:
                    mask |= (1 << i)
                    value += card_deadwood[i]
                all_melds.append(mask)
                meld_values.append(value)
            elif len(card_indices) >= 4:
                # Set of 4
                mask_all = 0
                value_all = 0
                for i in card_indices:
                    mask_all |= (1 << i)
                    value_all += card_deadwood[i]
                all_melds.append(mask_all)
                meld_values.append(value_all)
                
                # All sets of 3 from 4 cards
                for skip in range(len(card_indices)):
                    mask = 0
                    value = 0
                    for j, i in enumerate(card_indices):
                        if j != skip:
                            mask |= (1 << i)
                            value += card_deadwood[i]
                    all_melds.append(mask)
                    meld_values.append(value)
    
    # Enumerate runs: 3+ consecutive cards of the same suit
    for suit, suit_cards in by_suit.items():
        # suit_cards is sorted by rank_idx
        # Find all maximal consecutive sequences
        if len(suit_cards) < 3:
            continue
        
        # Extract rank indices and card indices
        suit_ranks = [rc[0] for rc in suit_cards]
        suit_indices = [rc[1] for rc in suit_cards]
        
        # Find all consecutive subsequences of length >= 3
        # Start from each position and extend as far as possible
        for start in range(len(suit_cards)):
            # Build consecutive sequence starting from this card
            seq_masks = [(1 << suit_indices[start])]
            seq_values = [card_deadwood[suit_indices[start]]]
            
            for end in range(start + 1, len(suit_cards)):
                # Check if this card continues the sequence
                if suit_ranks[end] == suit_ranks[end - 1] + 1:
                    new_mask = seq_masks[-1] | (1 << suit_indices[end])
                    new_value = seq_values[-1] + card_deadwood[suit_indices[end]]
                    seq_masks.append(new_mask)
                    seq_values.append(new_value)
                else:
                    break
            
            # Add all subsequences of length >= 3
            # seq_masks[0] is just the start card, seq_masks[1] is start+next, etc.
            # A run of length k starts at index k-1 in seq_masks (0-indexed)
            for length_minus_1 in range(2, len(seq_masks)):
                all_melds.append(seq_masks[length_minus_1])
                meld_values.append(seq_values[length_minus_1])
    
    if not all_melds:
        return total_deadwood
    
    # Sort melds by value (highest first) for better pruning
    paired = sorted(zip(meld_values, all_melds), reverse=True)
    meld_values = [p[0] for p in paired]
    all_melds = [p[1] for p in paired]
    
    num_melds = len(all_melds)
    
    # Pre-compute which melds conflict with each other (share cards)
    # This allows faster pruning during search
    conflicts = [0] * num_melds
    for i in range(num_melds):
        for j in range(num_melds):
            if i != j and (all_melds[i] & all_melds[j]):
                conflicts[i] |= (1 << j)
    
    # Search for optimal non-overlapping meld collection
    best = [total_deadwood]
    
    def solve(meld_idx: int, used_cards: int, current_deadwood: int):
        """
        Find minimum deadwood by selecting non-overlapping melds.
        
        Args:
            meld_idx: Index of next meld to consider
            used_cards: Bitmask of cards already in melds
            current_deadwood: Current deadwood total
        """
        # Update best if current is better
        if current_deadwood < best[0]:
            best[0] = current_deadwood
        
        # Base case: no more melds to consider
        if meld_idx >= num_melds:
            return
        
        # Upper bound pruning: even if we took all remaining melds
        # (ignoring overlaps), could we beat the best?
        remaining_value = 0
        for m in range(meld_idx, num_melds):
            if not (all_melds[m] & used_cards):
                remaining_value += meld_values[m]
        
        if current_deadwood - remaining_value >= best[0]:
            return
        
        # Try each remaining meld
        for m in range(meld_idx, num_melds):
            meld_mask = all_melds[m]
            
            # Skip if any card in this meld is already used
            if meld_mask & used_cards:
                continue
            
            # Use this meld
            solve(m + 1, used_cards | meld_mask, current_deadwood - meld_values[m])
    
    solve(0, 0, total_deadwood)
    return best[0]


# Test function
def test_count_deadwood():
    """Test the optimized implementation with provided examples."""
    test_cases = [
        ([('ace', 'diamonds'), ('ace', 'hearts'), ('ace', 'spades'),
          ('two', 'diamonds'), ('two', 'spades'), ('three', 'diamonds'),
          ('four', 'clubs'), ('four', 'diamonds'), ('four', 'hearts'),
          ('four', 'spades')], 2),
        
        ([('eight', 'diamonds'), ('eight', 'spades'), ('nine', 'clubs'),
          ('nine', 'diamonds'), ('nine', 'spades'), ('ten', 'clubs'),
          ('ten', 'diamonds'), ('ten', 'spades'), ('jack', 'clubs'),
          ('jack', 'spades')], 0),
        
        ([('two', 'hearts'), ('three', 'clubs'), ('three', 'spades'),
          ('six', 'spades'), ('seven', 'diamonds'), ('seven', 'spades'),
          ('eight', 'hearts'), ('eight', 'spades'), ('nine', 'hearts'),
          ('jack', 'clubs')], 42),
    ]
    
    for hand, expected in test_cases:
        result = count_deadwood_optimized(hand)
        status = "✓" if result == expected else "✗"
        print(f"Expected: {expected}, Got: {result} {status}")


if __name__ == "__main__":
    test_count_deadwood()