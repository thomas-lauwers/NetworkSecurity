from utils.math_utils import modinv

def dsa_recover_k_from_reused_nonce(h1, h2, s1, s2, q):
    """
    Recovers the nonce k if the same k was used for two different messages.
    s1 = k^-1 * (h1 + x*r) mod q
    s2 = k^-1 * (h2 + x*r) mod q
    s1 - s2 = k^-1 * (h1 - h2) mod q
    k = (h1 - h2) * (s1 - s2)^-1 mod q
    """
    return ((h1 - h2) * modinv(s1 - s2, q)) % q

def dsa_recover_x(s, k, h, r, q):
    """
    Recovers the private key x if the nonce k is known.
    s = k^-1 * (h + x*r) mod q
    x = (s*k - h) * r^-1 mod q
    """
    return ((s * k - h) * modinv(r, q)) % q
