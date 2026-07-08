% Base case: both lists empty
riffle([], [], [], _).

% Left mode: take from left first
riffle([H1|T1], [H2|T2], [H1, H2|Result], left) :- 
    riffle(T1, T2, Result, left).

% Right mode: take from right first  
riffle([H1|T1], [H2|T2], [H2, H1|Result], right) :- 
    riffle(T1, T2, Result, right).
