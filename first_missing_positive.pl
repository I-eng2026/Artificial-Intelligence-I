% Entry point - we can start by looking for 1 and then increase at each round.
first_missing_positive(Items, Result) :-
    find_missing(Items, 1, Result).

% Helper function to check if Candidate is in Items 
% If yes, then we try next int (Candidate + 1)
% If no, then Candidate is the answer 
find_missing(Items, Candidate, Result) :-
    member(Candidate, Items),
    NextCandidate is Candidate + 1,
    find_missing(Items, NextCandidate, Result).

find_missing(_Items, Candidate, Candidate).
