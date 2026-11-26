def bytes_to_long(b):
    return int.from_bytes(b, "big")

def long_to_bytes(n):
    if n == 0:
        return b"\x00"
    length = (n.bit_length() + 7) // 8
    return n.to_bytes(length, "big")
