"""Enclose the PC-91633 exponent with rational arithmetic (standard library)."""
from fractions import Fraction as Q


def atan_reciprocal(d, terms):
    """Bounds from consecutive partial sums of atan(1/d), d > 1."""
    s = sum(Q((-1)**j, (2*j+1) * d**(2*j+1)) for j in range(terms))
    t = s + Q((-1)**terms, (2*terms+1) * d**(2*terms+1))
    return min(s, t), max(s, t)


def enclosure(n, k):
    l5, u5 = atan_reciprocal(5, k)
    l239, u239 = atan_reciprocal(239, k)
    low_pi, high_pi = 16*l5 - 4*u239, 16*u5 - 4*l239
    m = Q(8, 9)
    total, term = Q(0), Q(1)
    for i in range(n):
        total += term
        term *= m * Q(2*i+1, 2*i+2)**2 * Q(i+1, i+2)
    return 2*low_pi*total/3, 2*high_pi*(total + term/(1-m))/3


def main():
    places = 30
    scale = 10**places
    n, k = 64, 8
    while True:
        lo, hi = enclosure(n, k)
        left = (scale * lo) // 1
        right = -((-scale * hi) // 1)
        if right - left <= 2:
            break
        n, k = n*2, k*2
    if not (Q(left, scale) <= lo <= hi <= Q(right, scale)):
        raise ArithmeticError("Outward rounding failed")
    print("Terms in the positive series:", n)
    print("Terms for each arctangent before bracketing:", k)
    for name, integer in [("Lower", left), ("Upper", right)]:
        print(name, f"{integer // scale}.{integer % scale:0{places}d}")
    print("Interval width:", Q(right-left, scale))


if __name__ == "__main__":
    main()
