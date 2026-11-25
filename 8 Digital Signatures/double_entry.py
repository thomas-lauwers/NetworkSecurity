import hashlib
import binascii

def sha256_int(m):
    return int(hashlib.sha256(m.encode()).hexdigest(), 16)

def modinv(a, m):
    return pow(a, -1, m)

def solve():
    p = 6746884642898045158586100770737756293393842294217621284683764334092675665317142415412395870329547530242099335486421376675198692609457054882379293678037631
    q = 828501186989456969634087545115821181461968049491
    g = 4771346124025851787008537691957768340119708194592789003251318422138883835679180113071550689720819538734622694321320763375269264613538770908685537501076695
    y = 51421953478148373341502434435209534945979140302697738580686333856428250387931563065532531018805972910300248283132473420251649607983785126255366520848710
    
    signatures = [
        {
            "message": "Transfer 10 EUR to Alice",
            "r": 259424547497814479088341768889640828593313868574,
            "s": 434602912726934846699458227108070269471546402108
        },
        {
            "message": "Transfer 25 EUR to Bob",
            "r": 259424547497814479088341768889640828593313868574,
            "s": 410136646881530712205473169074431276894954478027
        }
    ]
    
    m1 = signatures[0]["message"]
    r1 = signatures[0]["r"]
    s1 = signatures[0]["s"]
    
    m2 = signatures[1]["message"]
    r2 = signatures[1]["r"]
    s2 = signatures[1]["s"]
    
    h1 = sha256_int(m1) % q
    h2 = sha256_int(m2) % q
    
    # k = (H(m1) - H(m2)) * (s1 - s2)^-1 mod q
    k = ((h1 - h2) * modinv(s1 - s2, q)) % q
    
    # x = (s1 * k - H(m1)) * r^-1 mod q
    x = ((s1 * k - h1) * modinv(r1, q)) % q
    
    # Verify x
    if pow(g, x, p) == y:
        print("[+] Private key recovered and verified!")
    else:
        print("[-] Verification failed.")
        return

    # Decrypt flag
    enc_flag_hex = "59ac8f6ac4e5b3832ed05eea9b6abeb654b3bbf446a01dbe6b833be38968fc0cb9"
    enc_flag = binascii.unhexlify(enc_flag_hex)
    
    keystream = b""
    i = 0
    while len(keystream) < len(enc_flag):
        keystream += hashlib.sha256(f"{x}:{i}".encode()).digest()
        i += 1
        
    flag = bytes([b ^ k_byte for b, k_byte in zip(enc_flag, keystream)])
    try:
        print(f"Flag: {flag.decode()}")
    except:
        print(f"Flag bytes: {flag}")

if __name__ == "__main__":
    solve()
