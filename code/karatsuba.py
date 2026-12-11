from math import ceil, log10

#sdms = 0

def sdm(a: int, b: int):
    # global sdms
    # sdms += max(digits(a), digits(b))
    return a * b

def digits(n: int):
    if n == 0: return 1
    else: return int(ceil(log10(n + 1)))


def karatsuba(a: int, b: int):
    if digits(a) == 1 or digits(b) == 1:
        return sdm(a, b)
    else:
        sp = min(digits(a), digits(b)) // 2
        tsp = 10 ** sp

        a1, a0 = a // tsp, a % tsp
        b1, b0 = b // tsp, b % tsp

        k1 = karatsuba(a1, b1)
        k2 = karatsuba(a1 + a0, b1 + b0)
        k3 = karatsuba(a0, b0)

        return (tsp * tsp * k1) + tsp * (k2 - k1 - k3) + k3
