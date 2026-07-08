% sz(+N, -SZ)
% Finds the smallest number of form 777...000 divisible by N
sz(N, SZ) :-
    sz_search(N, 1, 0, SZ).

% sz_search(+N, +Sevens, +Zeros, -SZ)
% Systematically searches through seven-zero combinations
sz_search(N, Sevens, Zeros, SZ) :-
    seven_zero(Candidate, Sevens, Zeros),
    (   Candidate > 0, 0 =:= Candidate mod N ->
        SZ = Candidate
    ;   next_combination(Sevens, Zeros, NextSevens, NextZeros),
        sz_search(N, NextSevens, NextZeros, SZ)
    ).

% next_combination(+Sevens, +Zeros, -NextSevens, -NextZeros)
% Generates next combination in ascending order of total value
next_combination(Sevens, Zeros, NextSevens, NextZeros) :-
    (   Zeros > 0 ->
        % Try more sevens with fewer zeros
        NextSevens is Sevens + 1,
        NextZeros is Zeros - 1
    ;   % Move to next "generation" - more total digits
        NextSevens is 1,
        NextZeros is Sevens
    ).

% seven_zero(+N, +S, +Z)
% Creates number with S sevens followed by Z zeros
seven_zero(N, S, Z) :-
    (   S =:= 0 ->
        (   Z =:= 0 -> N = 0
        ;   N = 0  % Any number of zeros gives 0
        )
    ;   % Create S sevens: 777...7 = 7 * (10^S - 1) / 9
        Sevens is (7 * (10^S - 1)) // 9,
        % Multiply by 10^Z to add Z zeros
        N is Sevens * (10^Z)
    ).
