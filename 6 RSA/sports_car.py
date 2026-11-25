import json
import math
import binascii

def isqrt(n):
    if n < 0:
        return -1
    if n == 0:
        return 0
    x = int(math.isqrt(n))
    if x * x == n:
        return x
    return -1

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

def wiener_attack(n, e):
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

def solve():
    data = {"n": 122669927411406727028788626411679443825688776964989352296475427773238194525648382371552761821855169263312605721407880877201759835810127064710476447051953689721330492645804679815792399036086826175563763597773587160877571184108516088814876030806480091013658263418131474441195440823023139298901952911255011539271, "e": 93570199767358024291201010969804528185370907625457279260926085845016814204197871528076645182086290233543797522608794365343079838239595866737414231665735577696295318454369964329852287041541654159409978529168799334787687422979841162861038975098731934708646455041406657882224493351947655156228657436753078459681, "c": 63190008952747037070429205997813552737461029227687467209185847535467974587640762563475064539913916079017028949672905146132754696181065925175268042787315140973476806461302280659042070005545642451857859868819928731084766790121697292805285631884013218055705384394531201778850069464339792949444208423036622974887}
    n = data["n"]
    e = data["e"]
    c = data["c"]
    
    print(f"Running Wiener's Attack on n...")
    d = wiener_attack(n, e)
    
    if d:
        print(f"Found d: {d}")
        m = pow(c, d, n)
        
        # Convert m to hex, then to bytes
        m_hex = hex(m)[2:]
        if len(m_hex) % 2 != 0:
            m_hex = '0' + m_hex
        
        try:
            flag = binascii.unhexlify(m_hex).decode('utf-8')
            print(f"Flag: {flag}")
        except Exception as e_err:
            print(f"Error decoding: {e_err}")
            print(binascii.unhexlify(m_hex))
    else:
        print("Wiener's Attack failed to find d.")

if __name__ == "__main__":
    solve()
