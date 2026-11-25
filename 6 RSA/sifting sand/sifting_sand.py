import json
import math
import random
import os

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def pollard_rho(n):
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

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    else:
        g, y, x = extended_gcd(b % a, a)
        return g, x - (b // a) * y, y

def modinv(a, m):
    g, x, y = extended_gcd(a, m)
    if g != 1:
        raise Exception('modular inverse does not exist')
    else:
        return x % m

def solve():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    challenge_path = os.path.join(script_dir, "challenge.json")
    
    with open(challenge_path, "r") as f:
        challenge = json.load(f)
    
    n = challenge["n"]
    e = challenge["e"]
    ciphertext = challenge["ciphertext"]
    block_size = challenge["block_size"]
    original_length = challenge["original_length"]
    
    print(f"Factoring n = {n}...")
    p = pollard_rho(n)
    q = n // p
    
    print(f"Factors found: p = {p}, q = {q}")
    if p * q != n:
        print("Error: p * q != n")
        return

    phi = (p - 1) * (q - 1)
    d = modinv(e, phi)
    print(f"Calculated d = {d}")
    
    plaintext = bytearray()
    for c in ciphertext:
        m = pow(c, d, n)
        block = m.to_bytes(block_size, byteorder="big")
        plaintext.extend(block)
    
    message = plaintext[:original_length].decode("utf-8")
    print("\nDecrypted message:")
    print(message)

if __name__ == "__main__":
    solve()
