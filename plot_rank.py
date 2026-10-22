import numpy as np
import matplotlib.pyplot as plt
from math import comb


def ub_advanced(m, k):
    s = 0
    for a in range(max(0, m - k), m + 1):
        s += comb(m, a) * 2 ** (m - a)
    return s


n = 13
m = 3
ks = np.arange(14)
plt.plot(ks, [comb(n, k) for k in ks], label='Proposition 2')
plt.plot(ks, [2 * 3 ** m] * len(ks), label='Theorem 1')
plt.plot(ks, [ub_advanced(m, min(k, n - k)) for k in ks], label='Theorem 2')
plt.scatter(ks, [1, 7, 18, 26, 21, 21, 18, 18, 21, 21,
            26, 18, 7, 1], label='numerically found', color='black', marker='x')
plt.yscale('log')
plt.xlabel('k')
plt.ylabel('$\\chi(D_{n, k})$')
plt.legend()
plt.show()
