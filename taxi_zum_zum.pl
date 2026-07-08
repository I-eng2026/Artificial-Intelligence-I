% taxi_zum_zum(+Moves, -Pos)
% Simulates a taxicab moving on a 2D grid starting at (0,0) facing north
taxi_zum_zum(Moves, Pos) :-
    string_chars(Moves, MoveList),
    % Start at (0,0) facing north (0,1)
    execute_moves(MoveList, (0,0), (0,1), Pos).

% Base case: no more moves, return current position
execute_moves([], Pos, _, Pos).

% Move forward: add direction vector to current position
execute_moves([f|Rest], (X,Y), (Dx,Dy), FinalPos) :-
    NewX is X + Dx,
    NewY is Y + Dy,
    execute_moves(Rest, (NewX,NewY), (Dx,Dy), FinalPos).

% Turn left: rotate direction vector 90 degrees counterclockwise
% (Dx,Dy) -> (-Dy,Dx)
execute_moves([l|Rest], Pos, (Dx,Dy), FinalPos) :-
    NewDx is -Dy,
    NewDy is Dx,
    execute_moves(Rest, Pos, (NewDx,NewDy), FinalPos).

% Turn right: rotate direction vector 90 degrees clockwise
% (Dx,Dy) -> (Dy,-Dx)
execute_moves([r|Rest], Pos, (Dx,Dy), FinalPos) :-
    NewDx is Dy,
    NewDy is -Dx,
    execute_moves(Rest, Pos, (NewDx,NewDy), FinalPos).