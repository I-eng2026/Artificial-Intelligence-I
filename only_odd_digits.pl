%base case: single digits.
only_odd_digits(N) :- N < 10, 1 is N mod 2.

% Recursive case.
only_odd_digits(N) :- N >= 10,
Last is N mod 10,
1 is Last mod 2,
Remaining is N div 10,
only_odd_digits(Remaining).
