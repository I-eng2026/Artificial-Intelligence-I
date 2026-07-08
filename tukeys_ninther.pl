% tukeys_ninther(+Items, -M)
% Finds approximate median using Tukey's ninther algorithm
tukeys_ninther([Item], Item) :- !.
tukeys_ninther(Items, M) :-
    split_into_triplets(Items, Triplets),
    maplist(median_of_three, Triplets, Medians),
    tukeys_ninther(Medians, M).

% split_into_triplets(+List, -Triplets)
% Splits a list into groups of three elements
split_into_triplets([], []).
split_into_triplets([A, B, C|Rest], [[A, B, C]|RestTriplets]) :-
    split_into_triplets(Rest, RestTriplets).

% median_of_three(+Triplet, -Median)
% Finds the median of exactly three elements
median_of_three([A, B, C], Median) :-
    sort([A, B, C], [_, Median, _]).