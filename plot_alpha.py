import numpy as np
import matplotlib.pyplot as plt


def H2(p):
    return -p * np.log2(p) - (1 - p) * np.log2(1 - p)


def alpha_p(p):
    q = np.minimum(p, 1 - p)
    res = np.full_like(p, np.log2(3) / 4)
    mask = q <= 1 / 6
    res[mask] = q[mask] + H2(4 * q[mask]) / 4
    return res


ps = np.arange(0, 1, 1e-3)
plt.plot(ps, H2(ps), label='Proposition 2')
plt.plot(ps, [np.log2(3) / 4] * len(ps), label='Theorem 1')
plt.plot(ps, alpha_p(ps), label='Theorem 2')
plt.xlabel('p')
plt.ylabel('$\\alpha$')
plt.legend()
plt.show()
