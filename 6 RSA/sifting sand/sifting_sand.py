import json
import os
from utils.math_utils import pollard_rho, modinv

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
