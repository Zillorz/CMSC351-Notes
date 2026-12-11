# Karatsuba's Algorithm
Intro: Suppose we want to multiply two decimal numbers

Say (42)(81)

```
    42
*   81
------
     2
    40
   160 
+ 3200  
------
  3402 
```

Here, we digit 4 single digit multiplications (SDMs), which where: 1 x 2, 1 x 4, 8 x 2, 8 x 4,
then we did some addition

Given two N digit numbers, we would do N^2 SDMs to multiply them using our method (additions are negligible)

Can we do better?

### Process
Let's say we have two two digit numbers, A, B. Such that
$A = 10A_1 + A_0$ 
$B = 10B_1 + B_0$

Then
$AB = (10A_1 + A_0)(10B_1 + B_0) = 100A_1B_1 + 10A_1B_0 + 10A_0B_1 + A_0B_0$

Sideline:
$$
\text{Say we have}
(a_0 + a_1) * (b_0 + b_1) = a_0b_0 + a_1b_0 + a_0b_1 + a_1b_1
\text{And}
a_1b_0 + a_0b_1 = (a_0 + a_1) * (b_0 + b_1) - a_0b_0 + a_1b_1
$$

Plug this into our original
$$
AB = 10^2 A_1B_1 + 10[(A_0 + A_1)(B_0 + B_1) - A_0B_0 - A_1B_1] + A_0B_0
$$

Now we only have 3 SDM's!

Note: $(A_0 + A_1)(B_0 + B_1)$ may not be an SDM, it can be up to 18x18. For now let's pretend it's an SDM

Now let's apply this to 2, 4 digit numbers.
Let's let A\_1 and A\_0 be two digit numbers, and to multiply them, call our process from before

$AB = 10^4 A_1B_1 + 10^2[(A_0 + A_1)(B_0 + B_1) - A_1B_1 - A_0B_0] + A_0B_0$

Extrapolate further, let A and B be n digit numbers, where N is even


$AB = 10^n A_1B_1 + 10^{\frac{n}{2}}[(A_0 + A_1)(B_0 + B_1) - A_1B_1 - A_0B_0] + A_0B_0$

### Complexity
- Doing the shifts and adds takes θ(n) time
- Multiplying an N digit number needs 3 N/2 digit multiplications

T(n) = 3T(n/2) + θ(n)

Applying master theorem, θ(n^lg 3) approx θ(n^1.58) 


