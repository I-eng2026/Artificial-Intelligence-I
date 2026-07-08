% entry point we will isolate A and compute a new goal 
three_summers([H|T], Goal, H, B, C) :- NewGoal is Goal - H, two_summers(T, NewGoal, B, C).

% if A is wrong, we let prolog backtrack all the way to the three_summers call and we recurse changing the candidate for A 
three_summers([_|T], Goal, A, B, C) :- three_summers(T, Goal, A, B, C).

% Solution found using current A and B 
two_summers([H|T], Goal, H, C) :- LastGoal is Goal - H, member(LastGoal, T), C = LastGoal.

% if C cannot be found with current A and B then either B is wrong in that case we recurse two summers with the next candidate for B
two_summers([_ | T], Goal, B, C) :- two_summers(T, Goal, B, C).
