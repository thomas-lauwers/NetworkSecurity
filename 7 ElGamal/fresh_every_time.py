import binascii

def modinv(a, m):
    return pow(a, -1, m)

def solve():
    p = 11655642371051559137021899193675264155833927634094563432113185127386727205937460119710022717731068222597389976317754800759209574764650965841375803852559979
    g = 2
    y = 9800591634283795563239010288422807427250772972248905077913156331845129940720568824686127789650137814974517570792931867542026304326067442859164029332748259
    
    known_plaintext = "Nonces are never reused here"
    cipher_known = [
        726165901378818488750786046596493668798455654658493585910920536506207866423249818315152749655239314337245134709139284691522382964425139468255912942239510,
        8759566829194606197686812395646595794049488302474261788961896130436950485994883615535090565469512484522090257967282046589703760298560800614883747636114689
    ]
    cipher_flag = [
        1452331802757636977501572093192987337596911309316987171821841073012415732846499636630305499310478628674490269418278569383044765928850278936511825884479020,
        3467989230295532481326431340093805895254662271351805318280358781960118688260750373485102961759337253216408588463968428735046199681348104481230934531159373
    ]

    m_known = int.from_bytes(known_plaintext.encode(), 'big')
    
    c1_known, c2_known = cipher_known
    c1_flag, c2_flag = cipher_flag
    
    # Check relationship between nonces
    if c1_flag == (c1_known * g) % p:
        print("[+] Hypothesis confirmed: k_flag = k_known + 1")
    else:
        print("[-] Hypothesis failed: k_flag != k_known + 1")
        # Check for other small increments or decrements if needed
        return

    # c2_known = m_known * y^k_known mod p
    # S_known = y^k_known = c2_known * m_known^-1 mod p
    s_known = (c2_known * modinv(m_known, p)) % p
    
    # S_flag = y^k_flag = y^(k_known + 1) = S_known * y mod p
    s_flag = (s_known * y) % p
    
    # m_flag = c2_flag * S_flag^-1 mod p
    m_flag = (c2_flag * modinv(s_flag, p)) % p
    
    flag_bytes = m_flag.to_bytes((m_flag.bit_length() + 7) // 8, 'big')
    try:
        flag = flag_bytes.decode()
        print(f"Flag: {flag}")
    except Exception as e_err:
        print(f"Error decoding: {e_err}")
        print(f"Decoded bytes: {flag_bytes}")

if __name__ == "__main__":
    solve()
