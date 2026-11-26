from utils.math_utils import modinv

def elgamal_decrypt(c1, c2, x, p):
    """
    Standard ElGamal decryption.
    c1 = g^k mod p, c2 = m * y^k mod p, x = private key
    """
    s = pow(c1, x, p)
    m = (c2 * modinv(s, p)) % p
    return m

def elgamal_recover_shared_secret(c2, m, p):
    """
    Recovers the shared secret s = y^k mod p if m is known.
    c2 = m * s mod p
    """
    return (c2 * modinv(m, p)) % p
