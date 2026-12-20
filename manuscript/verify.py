"""Finite arithmetic for Proof of Svinin's forward gcd conjecture."""

from fractions import Fraction
from math import gcd


def check(condition, location):
    if not condition:
        raise ArithmeticError(location)


def val2(number):
    number = Fraction(number)
    def order(integer):
        return (integer & -integer).bit_length() - 1
    return order(number.numerator) - order(number.denominator)


def step(first, second):
    return (4 * second + 2) / (first * second * (second + 4))


def chart(u, w):
    z = w + 1
    R = u * w * (w + 8)
    A, B = R + 16 * z, R + 2 * z
    C = u * (w + 8) * A + 4 * z * B
    D = u * (w + 8) * A + 32 * z * B
    E = u * A * (8 * w * B + A) + 32 * z**2 * B * (u * w + 2)
    F = u * (w + 8)**2 * A * (u * w + 2) + 4 * w * B**2 + 32 * A * B
    H, J = u * w * C * F, D * E
    return [(u, 1), (w, 2), (8*z, R), (u*(w+8)*A, 8*z*B),
            (4*w*B*C, A*D), (J, H), (u*A*F*(2*J+H), 2*B*E*(J+4*H))]


def pos_mod(numerator, denominator):
    return numerator * pow(denominator, -1, 8) % 8


class Polynomial:
    def __init__(self, terms):
        self.terms = {exponents: coef for exponents, coef in terms.items() if coef}

    @staticmethod
    def lift(number):
        return number if isinstance(number, Polynomial) else Polynomial({(0, 0): number})

    def __add__(self, other):
        result = self.terms.copy()
        for powers, coef in self.lift(other).terms.items():
            result[powers] = result.get(powers, 0) + coef
        return Polynomial(result)

    def __mul__(self, other):
        result = {}
        for (left_u, left_w), left in self.terms.items():
            for (right_u, right_w), right in self.lift(other).terms.items():
                powers = left_u + right_u, left_w + right_w
                result[powers] = result.get(powers, 0) + left*right
        return Polynomial(result)

    __radd__ = __add__
    __rmul__ = __mul__

    def __pow__(self, exponent):
        check(exponent == 2, 'square exponent')
        return self * self


def check_polynomial_chart():
    first_variable = Polynomial({(1, 0): 1})
    second_variable = Polynomial({(0, 1): 1})
    terms = chart(first_variable, second_variable)
    for index in range(5):
        (num0, den0), (num1, den1), (num2, den2) = terms[index:index+3]
        lhs = num2 * num0 * num1 * (num1 + 4*den1)
        rhs = den2 * den0 * den1 * (4*num1 + 2*den1)
        check(lhs.terms == rhs.terms, 'five-step polynomial identity')


def check_chart():
    valuations, forcing = [], []
    for u, w, expected in [(1, 3, (3, 3, 1)), (3, 1, (5, 1, 3))]:
        terms = chart(u, w)
        scaled = [(terms[4][0] // 4, terms[4][1]), terms[5],
                  (terms[6][0], terms[6][1] // 2)]
        check(tuple(pos_mod(num, den) for num, den in scaled) == expected,
              'residue chart')
        ratios = [Fraction(num, den) for num, den in terms]
        for index in range(5):
            check(step(ratios[index], ratios[index+1]) == ratios[index+2],
                  'rational check at chart representative')
            valuations.append(val2(ratios[index]))
            forcing.append(val2(ratios[index] * (4 + ratios[index+1])))
    check(valuations == [0, -1, 5, -5, 2, 0, -1, 4, -4, 2], 'ratio valuations')
    check(forcing == [-1, 1, 0, -1, 2, -1, 1, 0, -1, 2], 'forcing valuations')
    return valuations, forcing


def check_first_zero():
    from itertools import product
    for seed in product(range(1, 7), repeat=6):
        x, y = list(seed[:3]), list(seed[3:])
        u, v = [x[i]*y[i+1]*pow(y[i]*x[i+1], -1, 7) % 7 for i in (0, 1)]
        order = [v, 4*pow(u*v, -1, 7) % 7, u]
        predicted = 3 + order.index(3) if 3 in order else None
        actual = None
        for i in range(3):
            P, Q = x[i+1]*y[i+2], x[i+2]*y[i+1]
            y.append((4*P + 2*Q)*pow(x[i], -1, 7) % 7)
            x.append((P + 4*Q)*pow(y[i], -1, 7) % 7)
            if x[-1]*y[-1] == 0:
                check(x[-1] == y[-1] == 0, 'simultaneous zero')
                actual = i + 3
                break
        check(predicted == actual, 'first zero modulo 7')



def check_mod7():
    x = [1,1,2,4,3,3,1,3,4,3,5,1,1,2,1,4,6,5,1,6,2,3,3,4,1,4,4,4,5,6,1,5,1,3,6,2]
    y = [1,1,3,2,5,4,2,6,5,3,5,5,4,1,6,1,5,1,1,6,3,5,5,3,2,1,5,4,5,2,4,6,6,6,5,6]
    check(x[:3] == [1, 1, 2] and y[:3] == [1, 1, 3], 'mod-7 initial terms')
    for i in range(36):
        j, k, l = ((i + offset) % 36 for offset in (1, 2, 3))
        check(x[i] % 7 and y[i] % 7, 'mod-7 units')
        check((x[i]*y[l] - 4*x[j]*y[k] - 2*x[k]*y[j]) % 7 == 0, 'mod-7 y equation')
        check((y[i]*x[l] - 4*y[j]*x[k] - y[k]*x[j]) % 7 == 0, 'mod-7 x equation')


def coeff(index, extra, offsets):
    carry, residue = divmod(index, 10)
    linear = residue + extra
    return (5*carry*carry + linear*carry + offsets[residue], 10*carry + linear, 5)


def check_coefficients(s, t):
    c = [0, 0, 1, 0, 2, 1, 2, 3, 3, 5]
    d = [0, 0, 0, 4, 1, 2, 3, 3, 7, 5]
    for index in range(10):
        aa = [coeff(index + j, 0, c) for j in range(4)]
        bb = [coeff(index + j, 2, d) for j in range(2)]
        first = [p3 - p2 - p1 + p0 for p0,p1,p2,p3 in zip(*aa)]
        second = [q1 - p1 - q0 + p0 for q0,q1,p0,p1 in zip(*bb,*aa[:2])]
        check(first == [t[index], 0, 0], 'first polynomial recurrence')
        check(second == [s[index], 0, 0], 'second polynomial recurrence')
    return c, d


def check_prefix(c, d):
    x, y = [1, 1, 2], [1, 1, 3]
    for i in range(98):
        new_y, rem_y = divmod(4*x[i+1]*y[i+2] + 2*x[i+2]*y[i+1], x[i])
        new_x, rem_x = divmod(4*y[i+1]*x[i+2] + y[i+2]*x[i+1], y[i])
        check(rem_x == rem_y == 0 and min(new_x, new_y) > 0, 'exact positive division')
        x.append(new_x)
        y.append(new_y)
    check(x[3:9] == [11,164,4210,274828,51195896,19837002616], 'Svinin x table')
    check(y[3:9] == [16,194,6892,559512,80551288,34641433216], 'Svinin y table')
    previous = 1
    for i, (xx, yy) in enumerate(zip(x, y)):
        q, r = divmod(i, 10)
        a, b = 5*q*q+r*q+c[r], 5*q*q+(r+2)*q+d[r]
        common = gcd(xx, yy)
        check((a, b) == (val2(xx), val2(yy)), 'prefix valuations')
        check(common == 2**min(a, b) and common >= previous, 'prefix gcd')
        e = min(a, b)
        check(-9 <= 20*e-i*i <= 24, 'sharp bounds')
        check((20*e-i*i == -9) == (r == 3), 'lower equality')
        check((20*e-i*i == 24) == (r == 4 and q >= 1), 'upper equality')
        if i:
            check((common == previous) == (i-1 in (0,1,2,4,7,9,12,14)), 'plateau')
        previous = common


if __name__ == '__main__':
    check_first_zero()
    print('First zero modulo 7 checked on all 46,656 unit seeds through the first three updates.')
    check_mod7()
    print('Mod 7: 36 cyclic windows, both equations and both unit conditions.')
    check_polynomial_chart()
    print('Ratio identities: five cleared-denominator identities in Z[u,w].')
    s, t = check_chart()
    print('Mod 8: both chart transitions and their valuation rows.')
    c, d = check_coefficients(s, t)
    print('Valuation formulas: both recurrences checked coefficientwise in 10 residue classes.')
    check_prefix(c, d)
    print('Exact integer prefix: indices 0 through 100, both valuations and the nondecreasing power-of-two gcd.')
