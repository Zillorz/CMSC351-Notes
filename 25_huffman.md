# Huffman Coding

Let's say we have the string, HEYYY, and we want to turn it to binary

A) Let's try a trivial encoding
H -> 00
E -> 01
Y -> 10

HEYYY = 0001101010
10 bits, can we do better?

B) Let's try
H = 0
E = 1
Y = 01

HEYYY = 01010101
8 bits, but wait
YYYY  = 01010101
HEHEHEHE = 01010101

This is ambiguous! So it's not useful for us.

C)
H = 0
E = 10
Y = 11

HEYYY = 010111111
9 bits


D) Y is repeated the most, so let's give it the shortest bitstring
H = 10
E = 11
Y = 0

HEYYY = 1011000
7 bits, which is our best so far.


### Definitions
A) A fixed-length code: Every char gets the same # of bits
B) A prefix code: no char's bit string is a prefix of another char's bit string

obs: FLC -> PC, but PC is NOT a FLC

C) Huffman gave an algorithm which generates a prefix code and also produces min # bits for the word.

### Examples

A) HEYYY

1. Create a forest w/ each tree is a root of the form "char:occurences"
2. Iterate, pick the smallest 2 roots (by occurences) and create a new tree with
the root with the value being the number of occurences summed together and the children being the trees picked
3. Continue until one tree remains
4. Now, every leaf is of the form "char:occurences", while other nodes are just "occurences" (also, we have a binary tree)
5. Encode each branch with a 0 or 1, and we get a PC

### Extra
A) Huffman proved that this PC leads to a minimum encoding
B) Have to have an entire word ahead of time
C) Lots of possible results due to child order and 0, 1 assignment.
D) Some results could have different tree structures
E) Trees are stored as nodes in a min heap


