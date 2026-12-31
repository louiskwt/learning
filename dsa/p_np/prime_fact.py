import math

# This is NP
# when n is the input integer, the BigO is O(sqrt(n)) but when s is the size of the input in bits, it is O(sqrt(2^s)) which is exponential.
def prime_factors(n: int) -> list[int]:
    factors = []
    while n % 2 == 0:
        n = n // 2
        factors.append(2)

    for i in range(3, round(math.sqrt(n)) + 1, 2):
        while n % i == 0:
            factors.append(i)
            n = n // i

    if n > 2:
        factors.append(n)
    return sorted(factors)
         
