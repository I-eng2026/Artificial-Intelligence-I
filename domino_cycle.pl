% domino is (A:int between(1,6) and B: int between(1,6)) 

% first we will isolate the head of the list and unify it with A and B on the next recursive call.
% The base case keeps two dominos, the first and the last. compares them to check cycle. 
% At every recursion we need the first head (only used once we reach base case), the previous head, the head we are currently holding, and the Tail. We compare the previous and current head and recurse on the tail placing the current head as previous 


% helper function to compare the pips
% we are not using == as it won't work with unbound variables.
compare((_, B), (C, _)) :- B = C.

% Base case where tail is empty may need another arg  
domino_cycle([], Last, First) :- compare(Last, First).

% Recursive case, we have Head, Tail, Previous Head, First Head. So we check chaining 
domino_cycle([(A, B)|T], Prev, First) :- 
    between(1, 6, A),
    between(1, 6, B),
    compare(Prev, (A,B)),
    domino_cycle(T, (A,B), First).

% Entry point, we isolate the head and place a copy as first head 
domino_cycle([(A, B)|T]) :-
    between(1, 6, A),
    between(1, 6, B),
    domino_cycle(T, (A, B), (A, B)).

