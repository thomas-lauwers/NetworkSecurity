from utils.math_utils import crt, nroot, extended_gcd, modinv, continued_fraction, convergents, isqrt

def hastad_broadcast_attack(items, e):
    """
    items: list of (c, n) tuples
    e: public exponent
    """
    m_exp_e = crt(items)
    return nroot(m_exp_e, e)

def common_modulus_attack(c1, c2, e1, e2, n):
    """
    Recovers m when the same m was encrypted with (n, e1) and (n, e2).
    """
    g, a, b = extended_gcd(e1, e2)
    
    if g != 1:
        raise ValueError("GCD of exponents must be 1")
    
    if a < 0:
        c1 = modinv(c1, n)
        a = -a
    if b < 0:
        c2 = modinv(c2, n)
        b = -b
        
    m = (pow(c1, a, n) * pow(c2, b, n)) % n
    return m

def wiener_attack(n, e):
    """
    Recovers d when d < (1/3) * n^(1/4).
    """
    cf = continued_fraction(e, n)
    for k, d in convergents(cf):
        if k == 0:
            continue
        
        # ed - k*phi = 1  => phi = (ed - 1) // k
        if (e * d - 1) % k != 0:
            continue
        
        phi = (e * d - 1) // k
        
        # p+q = n - phi + 1
        # (x - p)(x - q) = x^2 - (p+q)x + pq = 0
        s = n - phi + 1
        
        # Discriminant: D = s^2 - 4n
        D = s * s - 4 * n
        if D < 0:
            continue
            
        root = isqrt(D)
        if root != -1:
            # Found p and q
            p = (s + root) // 2
            q = (s - root) // 2
            if p * q == n:
                return d
    return None
