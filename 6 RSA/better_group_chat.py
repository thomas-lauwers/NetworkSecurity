import binascii

def nroot(n, k):
    low = 0
    high = n
    while low <= high:
        mid = (low + high) // 2
        p = pow(mid, k)
        if p == n:
            return mid
        if p < n:
            low = mid + 1
        else:
            high = mid - 1
    return high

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

def crt(items):
    N = 1
    for a, n in items:
        N *= n
    result = 0
    for a, n in items:
        m_val = N // n
        result += a * m_val * modinv(m_val, n)
    return result % N

def solve():
    c1 = 4850370392558546246514347977200533994365629758026446799011726901926708724622211014226334371049610550361890519867189929979584471402256962154336291435115051
    c2 = 925617903172905686269738952522261745702184896278505458752644606331005606645434745821220926157589689810610208801632143105341568799172893809891456144217115
    c3 = 2994423788477786683957292040074194773241360803967764595369415279413166689378856118141236282313151996675193996235975547015423084485479505234160311764632711

    n1 = 6601514513649518920279892901564780522279009526315196379648408183598423266464743370237155844444550168426968544125632903695330764069391957257462703561896377
    n2 = 4758647878178723152629896429350683984908320113752214897868471446510112022142441754789895950762103788607490506293471670252683896806829881757270373888385173
    n3 = 6213681056262749062269306419456728479083164147822700073811694198951746102333940461427250166224159413319657684140862766752983555691560924447981288319056509
    e = 3

    m_exp_e = crt([(c1, n1), (c2, n2), (c3, n3)])
    m = nroot(m_exp_e, e)

    # Convert m to hex, then to bytes
    m_hex = hex(m)[2:]
    if len(m_hex) % 2 != 0:
        m_hex = '0' + m_hex

    try:
        flag = binascii.unhexlify(m_hex).decode('ascii')
        print(f"Flag: {flag}")
    except Exception as e_err:
        print(f"Error decoding: {e_err}")
        print(f"Hex: {m_hex}")
        print(binascii.unhexlify(m_hex))

if __name__ == "__main__":
    solve()
