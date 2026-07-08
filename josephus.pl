% josephus(+Men, +K, -Last)
% Solves the Josephus problem - finds the last person standing
josephus([Last], _, Last) :- !.
josephus(Men, K, Last) :-
    length(Men, Len),
    Len > 1,
    % Find position to eliminate (K-1 because of 0-indexing)
    Pos is (K - 1) mod Len,
    % Remove person at position Pos
    remove_at_position(Men, Pos, Remaining),
    % Continue with remaining people, starting from the same position
    rotate_to_start(Remaining, Pos, Rotated),
    josephus(Rotated, K, Last).

% remove_at_position(+List, +Pos, -Result)
% Removes element at position Pos (0-indexed) from List
remove_at_position(List, Pos, Result) :-
    length(Prefix, Pos),
    append(Prefix, [_|Suffix], List),
    append(Prefix, Suffix, Result).

% rotate_to_start(+List, +Pos, -Rotated)
% Rotates list so that element at position Pos becomes the new start
% But since we removed the element, we want the next element to be at start
rotate_to_start(List, Pos, Rotated) :-
    length(List, Len),
    (   Len =:= 0 ->
        Rotated = []
    ;   NewStart is Pos mod Len,
        length(Prefix, NewStart),
        append(Prefix, Suffix, List),
        append(Suffix, Prefix, Rotated)
    ).