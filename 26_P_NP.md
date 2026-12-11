# P vs NP

We care about the O(f(n)) class of certain functions.

1. Say we have a list of length N, can we find a subset such that the sum is 0?
2. Checking this problem is easy, just sum the numbers O(n)
3. Solving this problem is hard, there are very many subsets and not many shortcuts (there are some, but they barely help) O(2^n) brute force


## Decisions Problems
A) Informally: A decision problem is a yes/no problem which applies to specific things
B) Formally: A *decision problem* is a function, typically denoted Q, which takes an input called an instance and outs Y or N.

ex) Q: Given two #'s, do they add to 7. 
    if I={2, 5} then Q(I) = Y
    if I={1, 20} then Q(I) = N

ex) Q: Given a list, is it sorted?
    if I=\[1, 5, 7, 3\] then Q(I) = N
    if I=\[1, 3, 5, 7\] then Q(I) = Y

ex) Q: Given a graph, does it have a cycle?
    if I={{2}, {1, 3, 4}, {2, 4}, {2, 3}} then Q(I) = Y
    if I={{2, 3, 4}, {1}, {1}, {1, 5, 6}, {4}, {4}} then Q(I) = N


## Proofs/Witnesses/Certificates
A) Defn: given a D.P. Q and an instance I for which Q(I) = Y, a *witness* is some sort of evidence that it is Y

ex) if Q: given a set of int, is there a non-empty subset which adds to 0?
    if I = { 4, 8, -3, 100, -9, 7 } then Q(I) = Y
    and a witness is {4, 8, -3, -9} and 4+8-3-9 = 0

ex) if Q: given a list, is it sorted then 
    if I = \[1, 3, 5, 9\] then Q(I) = Y
    and a witness is the fact that 1 <= 3 <= 5 <= 9

(B) Knowing Q(I) = Y doesn't mean that finding a witness is easy
    ex) if we have a set w/ 10^12 integers and you know ∃ a non-empty subset which adds to 0
        this doesn't mean it's easy to find the subset

(C) Given a DP Q and a instance I and a potential witness, if it turns out the witness isn't valid
    this doesn't mean that Q(I) = N

## D.P. v.s. non-DP
A decision problem is always one of YES/NO, some problems seem similar but are not.



## Turing Machines
A) Deterministic Turing Machine (DTM)
Formally, a DTM is a computer such that if it's in a certain state and we give it an instruction, it ends up in another state, and it's deterministic. Think of it as a computer running a code.

B) Non-deterministic Turing Machine (NTM)
An NTM could be in a state, get an instruction and end up in two states simultaneously. It's a thought experiment. Extremely powerful.


## P
(A) defn: P is a set of D.P.
    Q ∈ P iff ∃ DTM which runs in polynomial time O(n^k) such that Q(I) = Y iff the DTM outputs Y.

ex: Q: is this list of length n sorted?
    Show Q ∈ P:
    Write code which checks if A\[i\] <= A\[i + 1\] for all 0 <= i <= n-2
    This runs in θ(n) which is O(n) which is polynomial time.

ex) Q: Given a weighted w/ V vertices (as a adj. matrix) and some int k>=0, are there two vertices whose dist bw is > k?
    Show Q ∈ P:
    Write code to execute Floyd's algorithm, find the max entry in the final matrix, if max(matr) > k return Y
    This runs in O(V^3) time which is polynomial time

ex) Q: Given a set with n elements, is there a non-empty subset such that it's sub is 0?
    We cannot easily write an algorithm in polynomial time for this.
    In fact, the best **I** can do is probably O(2^n/2)

## NP
A) defn: NP is a set of D.P.
    Q ∈ NP iff ∃NTM which runs in polynomial time such that Q(I) = Y iff the NTM outputs Y.

ex) We can write code for the subset problem which takes O(n) with a NTM

### Alternate definition of NP
C) Alternate defn (not formal): Given a DP Q, an instance I, and a witness, 
    can we write a DTM which checks if our witness is valid in polynomial time.

ex) Q: subset sum problem
    Given I = set of size n
    And x = a nonempty subset
    We add the elts in x say Y the the sum is 0, Runs in O(n) time

D) More formal alt defn
    We say Q ∈ NP if there is a DTM verifier denoted V(I, x) which runs in polynomial time
    which runs in polytime and: Q(I) = Y iff ∃x, V(I, x) = Y

note: our verifier V does not actually need to use the witness

### Relation between P and NP

1) Proving P is **in** NP

A) if Q ∈ P, there is a polytime algorithm A st A(x) = Y iff Q(I) == Y.
    We can use that algorithm A as our verifier V, Q ∈ NP.

B) A DTM is a non-branching NTM, so if we have a prover on a DTM, this prover can also work on an NTM


## Polynomial reducibility

A) Math Analogy
    
Is x^2 + 2x + 5 a polynomial? YES!

Is $\sin^2(x) + 2\sin(x) + 5$ a polynomial? NO!
But it is a polynomial function OF sin(x)
    
Is $f(x)^2 + 2f(x) + 5$ a polynomial? Only if $f(x) \in \mathbb{P}$.
it is a polynomial function of f(x)

B) Algorithmic analogy
Suppose we have a function ORACLE(x) which runs in O(?)

we then write code
```
A = 0
for i=1 to n:
    if ORACLE(i) == Y:
        A++
```

This code is polynomially reducible to the Oracle

C) A function is polynomially educable to another if it wraps the other in a "polynomial wrapper"

Oracle(x): Checks Justins back account, returns Y if he was exactly x dollars

A: For some n, does Justin have at most $N

```cpp
for(int i = 0; i < n; i++) {
    if (ORACLE(i)) { return true; }
}

return false;
```

obs: If our oracle was O(1), our code is O(n) which is polytime


