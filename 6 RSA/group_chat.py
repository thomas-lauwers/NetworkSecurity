
def nroot(n, k):
    low, high = 0, n
    while low <= high:
        mid = (low + high) // 2
        p = pow(mid, k)
        if p == n: return mid
        if p < n: low = mid + 1
        else: high = mid - 1
    return high

c = 1148176102467930159856714719821330971449602527964126426770344293712866719611027934580388248910690062744474773139786182084511607713966499366265508001141309234043702051769340910511513570512371901969864293
e = 3

if __name__ == "__main__":
    m = nroot(c, e)
    flag = m.to_bytes((m.bit_length() + 7) // 8, 'big').decode()
    print(flag)
