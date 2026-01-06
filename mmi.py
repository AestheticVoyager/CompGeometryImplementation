from typing import Tuple

def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """Extended Euclidean Algorithm
    Returns (gcd, x, y) such that ax + by = gcd(a, b)
    """
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def mod_inverse_eea(a: int, m: int) -> int:
    """Find modular multiplicative inverse using Extended Euclidean Algorithm
    Returns x such that (a * x) % m = 1
    Raises ValueError if inverse doesn't exist
    """
    gcd, x, y = extended_gcd(a, m)
    if gcd != 1:
        raise ValueError(f"Modular inverse doesn't exist for {a} mod {m}")
    return x % m

def mod_inverse_fermat(a: int, m: int) -> int:
    """Find modular multiplicative inverse using Fermat's Little Theorem
    Only works when m is prime
    Returns a^(m-2) mod m
    """
    if not (m > 1 and all(m % i for i in range(2, int(m**0.5) + 1))):
        raise ValueError(f"{m} is not prime, cannot use Fermat's theorem")
    return pow(a, m - 2, m)

def mod_inverse_binary_exponentiation(a: int, m: int) -> int:
    """Find modular multiplicative inverse using binary exponentiation
    Works for any m where gcd(a, m) = 1
    Uses Euler's theorem: a^φ(m) ≡ 1 (mod m)
    So inverse is a^(φ(m)-1) mod m
    """
    def euler_totient(n: int) -> int:
        """Compute Euler's totient function φ(n)"""
        result = n
        p = 2
        while p * p <= n:
            if n % p == 0:
                while n % p == 0:
                    n //= p
                result -= result // p
            p += 1
        if n > 1:
            result -= result // n
        return result
    phi = euler_totient(m)
    return pow(a, phi - 1, m)

def mod_inverse(a: int, m: int, method: str = 'eea') -> int:
    """Unified function to find modular multiplicative inverse
    Args:
        a: The number to find inverse for
        m: The modulus
        method: 'eea' (Extended Euclidean Algorithm - default),
                'fermat' (Fermat's theorem - m must be prime),
                'euler' (Euler's theorem)
    Returns:
        The modular multiplicative inverse
    Raises:
        ValueError: If inverse doesn't exist or invalid method
    """
    if m <= 1:
        raise ValueError(f"Modulus must be > 1, got {m}")
    a = a % m
    if a == 0:
        raise ValueError(f"Cannot find inverse of 0 modulo {m}")
    if method == 'eea':
        return mod_inverse_eea(a, m)
    elif method == 'fermat':
        return mod_inverse_fermat(a, m)
    elif method == 'euler':
        return mod_inverse_binary_exponentiation(a, m)
    else:
        raise ValueError(f"Unknown method: {method}. Use 'eea', 'fermat', or 'euler'")

if __name__ == "__main__":
    print("Modular Multiplicative Inverse Examples")
    print("=" * 50)
    test_cases = [
        (3, 11),   # Prime modulus
        (5, 12),   # Non-prime modulus
        (7, 13),   # Prime modulus
        (2, 9),    # Non-prime modulus
    ]
    for a, m in test_cases:
        print(f"\nFinding inverse of {a} modulo {m}:")
        try:
            # Method 1: Extended Euclidean Algorithm (always works if inverse exists)
            inv_eea = mod_inverse(a, m, 'eea')
            print(f"  Extended Euclidean Algorithm: {inv_eea}")
            print(f"    Verification: ({a} * {inv_eea}) % {m} = {(a * inv_eea) % m}")
        except ValueError as e:
            print(f"  Extended Euclidean Algorithm: {e}")
        try:
            # Method 2: Fermat's theorem (only for prime modulus)
            if all(m % i for i in range(2, int(m**0.5) + 1)):
                inv_fermat = mod_inverse(a, m, 'fermat')
                print(f"  Fermat's theorem: {inv_fermat}")
                print(f"    Verification: ({a} * {inv_fermat}) % {m} = {(a * inv_fermat) % m}")
            else:
                print(f"  Fermat's theorem: Not applicable (modulus {m} is not prime)")
        except ValueError as e:
            print(f"  Fermat's theorem: {e}")
        try:
            # Method 3: Euler's theorem
            inv_euler = mod_inverse(a, m, 'euler')
            print(f"  Euler's theorem: {inv_euler}")
            print(f"    Verification: ({a} * {inv_euler}) % {m} = {(a * inv_euler) % m}")
        except ValueError as e:
            print(f"  Euler's theorem: {e}")
    # Practical example: Solving linear congruence
    print("\n" + "=" * 50)
    print("Practical Example: Solving Linear Congruence")
    print("Solve: 7x ≡ 3 (mod 13)")
    a, b, m = 7, 3, 13
    try:
        a_inv = mod_inverse(a, m)
        x = (b * a_inv) % m
        print(f"  Inverse of {a} mod {m} is {a_inv}")
        print(f"  Solution: x ≡ {b} * {a_inv} (mod {m})")
        print(f"           x ≡ {x} (mod {m})")
        print(f"  Verification: {a} * {x} mod {m} = {(a * x) % m}, expected {b}")
    except ValueError as e:
        print(f"  Error: {e}")
    # Example where inverse doesn't exist
    print("\n" + "=" * 50)
    print("Case where inverse doesn't exist:")
    print("Find inverse of 4 modulo 8")
    try:
        inv = mod_inverse(4, 8)
        print(f"  Inverse: {inv}")
    except ValueError as e:
        print(f"  Error: {e}")
        print("  Reason: gcd(4, 8) = 4 ≠ 1, so inverse doesn't exist")
