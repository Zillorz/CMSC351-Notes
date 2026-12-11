# Minimax

Intro: Minimax can help us make good decisions involving worst case options.

Example:
A) Suppose max and min play a game
- max wants max value, min wants min value
- sps it's max's turn and max has 2 choices, A or B. (Height 1 tree with A, B being edge annotations and nodes having a 'score')
- Max will choose the higher value between A or B, which in our case is B.

B) This time, let min make a move after max
- Height 2 tree, leaves have a score/value
- Root node is max's turn, then min's, then max's again


Alg: The leaves are filled in using a heuristic fun. 
Then, we fill in from the bottom up depending on who's turn it is.
- The heurisitic fun is chosen - it assigns a value depending on the arrangement of the game.

Tic-Tac-Toe
- max is X, and goes first
- Look two moves (max, then min)
- use board symmetry

Heuristic fun: Define an open-winning line (OWL) to be a line containing a player's piece but not the opponents.
H = \#owls for X - \#owls for O

First, X has 3 moves (Center, Corner, Edge)

Then, there are MANY moves that O can make after. (Draw it out).

When min goes, it chooses between minimum of the leaves, which gives us

Center -> 1
Corner -> -1
Edge -> -2

So center is the best* first move!
