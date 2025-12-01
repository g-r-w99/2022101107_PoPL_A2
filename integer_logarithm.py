# integer_logarithm.py
# mapcode for integer logarithm in a given base

from mapcode_framework import MapCode

def rho_ilog(b, n):
    return (b, n, 0)

def F_ilog(b, n, k):
    if b <= 1 or n < b:
        return (b, n, k)   # fixed point
    return (b, n // b, k + 1)

def pi_ilog(b, n, k):
    return k

# create a mapcode instance
ilog_mapcode = MapCode(rho_ilog, F_ilog, pi_ilog)

def integer_logarithm(b, n):
    """Compute ⌊log_b(n)⌋"""
    return ilog_mapcode.run((b, n))

def test(b, n):
    result = integer_logarithm(b, n)
    print(f"integer_logarithm( base:{b}, n:{n}) = {result}")

# testcases
if __name__ == "__main__":
    test(10, 1) # should be 0
    test(10, 9) # should be 0
    test(10, 10) # should be 1
    test(10, 1234) # should be 3
    test(2, 16) # should be 4
