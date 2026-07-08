% bulgarian_solitaire(+L, +K, -Moves)
% Finds number of moves to reach goal state [1,2,3,...,K] in Bulgarian solitaire
bulgarian_solitaire(L, K, Moves) :-
    bulgarian_solitaire_helper(L, K, 0, Moves).

% Helper predicate that counts moves
bulgarian_solitaire_helper(L, K, CurrentMoves, Moves) :-
    (   is_goal_state(L, K) ->
        Moves = CurrentMoves
    ;   bs_next(L, NextL),
        NextMoves is CurrentMoves + 1,
        bulgarian_solitaire_helper(NextL, K, NextMoves, Moves)
    ).

% bs_next(+Curr, -Next)
% Performs one Bulgarian solitaire move
bs_next(Curr, Next) :-
    length(Curr, Len),
    maplist(subtract_one, Curr, Decremented),
    exclude(is_zero, Decremented, NonZeros),
    Next = [Len|NonZeros].

% Helper predicate to subtract 1 from a number
subtract_one(X, Y) :-
    Y is X - 1.

% Helper predicate to check if a number is zero
is_zero(0).

% is_goal_state(+L, +K)
% Checks if L contains exactly the numbers 1,2,3,...,K
is_goal_state(L, K) :-
    sort(L, Sorted),
    numlist(1, K, Goal),
    Sorted = Goal.