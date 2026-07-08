# 111: Aye, eye, I - Optimized Version
#
# This implementation combines:
# 1. Pre-computed valid extensions: maps each 3-letter prefix to sorted valid next letters
# 2. Alphabetical ordering of moves to guarantee lexicographically smallest winning move
# 3. Mutable set with add/remove for backtracking-style trigram tracking (no copying)
# 4. Minimal state: only track the last 3 characters instead of the full growing string
# 5. Memoization with frozenset keys: cache win/lose results to avoid re-exploring
#    identical subtrees reached via different move orderings
#
# The frozenset key is created once per node. Its O(k) cost is amortized by
# the exponential savings from not re-exploring converging subtrees.

from typing import List, Optional

def wordomino(state: str, words: List[str]) -> Optional[str]:
    """
    Find the alphabetically lowest winning move in the word dominoes game.

    Game rules:
    - Players alternate extending the state with one letter (a-z)
    - The last 4 characters of the extended state must form a valid 4-letter word
    - The last 3 characters of the extended state must not appear as a trigram
      anywhere earlier in the state
    - The player unable to move loses

    A position is hot (winning) if at least one move leads to a cold (losing)
    successor. This function returns the alphabetically lowest such move,
    or None if the position is cold.

    Args:
        state: Current game state (string of letters)
        words: List of valid English words

    Returns:
        Single letter representing the winning move, or None if losing
    """
    # Pre-compute valid extensions: for each 3-letter prefix, which letters
    # can follow to form a valid 4-letter word? Sorted alphabetically so
    # the first winning move we find is guaranteed to be the smallest.
    valid_extensions = {}
    for w in words:
        if len(w) == 4:
            prefix = w[:3]
            if prefix not in valid_extensions:
                valid_extensions[prefix] = []
            valid_extensions[prefix].append(w[3])
    for prefix in valid_extensions:
        valid_extensions[prefix].sort()

    # Extract initial trigrams from the starting state
    used_trigrams = set()
    for i in range(len(state) - 2):
        used_trigrams.add(state[i:i + 3])

    # We only need the last 3 characters of the state to determine valid moves
    suffix = state[-3:] if len(state) >= 3 else state

    # Memoization cache: (suffix, frozenset(used_trigrams)) -> winning letter or None
    memo = {}

    def solve(suffix, used_trigrams):
        """
        Minimax search: return the alphabetically lowest winning move,
        or None if this position is cold (losing for the current player).

        Args:
            suffix: Last 3 characters of the current state
            used_trigrams: Mutable set of trigrams already seen in the state
        """
        # Only states with a 3-character suffix can form 4-letter words
        if len(suffix) < 3:
            return None

        # Build cache key once per node
        cache_key = (suffix, frozenset(used_trigrams))
        if cache_key in memo:
            return memo[cache_key]

        possible_moves = valid_extensions.get(suffix, [])
        result = None

        for c in possible_moves:
            # The new trigram is suffix[1:] + c (last 3 chars of extended state)
            new_trigram = suffix[1:] + c

            # Check trigram constraint: must not already appear in the state
            if new_trigram in used_trigrams:
                continue

            # Legal move found - check if opponent loses from the new position
            # Use backtracking: add trigram, recurse, then remove
            used_trigrams.add(new_trigram)
            opponent_result = solve(new_trigram, used_trigrams)
            used_trigrams.remove(new_trigram)

            # If opponent has no winning move, this is our winning move
            if opponent_result is None:
                result = c
                break

        # Cache and return
        memo[cache_key] = result
        return result

    return solve(suffix, used_trigrams)
