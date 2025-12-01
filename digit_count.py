# digit_count.py
# mapcode for counting digits in a given number 

from mapcode_framework import MapCode

def rho_digits(b, n):
    return (b, n, 0)

def F_digits(b, n, k):
    if b <= 1 or n < b:
        return (b, n, k)   # fixed point
    return (b, n // b, k + 1)

def pi_digits(b, n, k):
    return k + 1

# create a mapcode instance
digits_mapcode = MapCode(rho_digits, F_digits, pi_digits)

def count_digits(b, n):
    """Compute number of digits of n in base b"""
    return digits_mapcode.run((b, n))

def test(b, n):
    result = count_digits(b, n)
    print(f"count_digits( base ={b}, n:{n}) = {result}")


# test cases
if __name__ == "__main__":
    test(10, 1) # should be 1
    test(10, 9) # should be 1
    test(10, 10) # should be 2
    test(10, 1234) # should be 4
    test(2, 16) # should be 5