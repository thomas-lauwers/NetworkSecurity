import random
import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    else:
        g, y, x = extended_gcd(b % a, a)
        return g, x - (b // a) * y, y

def modinv(a, m):
    g, x, y = extended_gcd(a, m)
    if g != 1:
        raise ValueError('Modular inverse does not exist')
    else:
        return x % m

def crt(items):
    """
    Chinese Remainder Theorem.
    items: list of (a, n) tuples where x = a mod n
    """
    N = 1
    for a, n in items:
        N *= n
    result = 0
    for a, n in items:
        m_val = N // n
        result += a * m_val * modinv(m_val, n)
    return result % N

def nroot(n, k):
    """
    Calculates the integer k-th root of n using binary search.
    """
    if n < 0:
        if k % 2 == 0:
            raise ValueError("Negative number cannot have an even-th root")
        return -nroot(-n, k)
    if n == 0:
        return 0
    low = 0
    high = n
    # Better initial high for large n
    if n > 1:
        high = 1 << (n.bit_length() // k + 1)
    
    while low <= high:
        mid = (low + high) // 2
        if mid == 0:
            low = 1
            continue
        p = pow(mid, k)
        if p == n:
            return mid
        if p < n:
            low = mid + 1
        else:
            high = mid - 1
    return high

def isqrt(n):
    """
    Returns the integer square root if n is a perfect square, else -1.
    """
    if n < 0:
        return -1
    if n == 0:
        return 0
    x = math.isqrt(n)
    if x * x == n:
        return x
    return -1

def pollard_rho(n):
    """
    Pollard's rho algorithm for integer factorization.
    """
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    
    x = random.randint(2, n - 1)
    y = x
    c = random.randint(1, n - 1)
    g = 1
    
    def f(x, c, n):
        return (x * x + c) % n
    
    while g == 1:
        x = f(x, c, n)
        y = f(f(y, c, n), c, n)
        g = gcd(abs(x - y), n)
        
        if g == n:
            # Failure, try again with different parameters
            return pollard_rho(n)
            
    return g

def continued_fraction(n, d):
    res = []
    while d:
        res.append(n // d)
        n, d = d, n % d
    return res

def convergents(cf):
    nm = [0, 1]
    dn = [1, 0]
    for x in cf:
        nm.append(x * nm[-1] + nm[-2])
        dn.append(x * dn[-1] + dn[-2])
        yield nm[-1], dn[-1]

def is_prime(n, k=40):
    """
    Miller-Rabin primality test.
    :param n: Number to test
    :param k: Number of iterations
    :return: True if probably prime, False if composite
    """
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0: return False

    # Write n-1 as 2^r * d
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True
