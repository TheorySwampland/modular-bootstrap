"""Reproduce the finite inequalities in gaussian-cold-saddle-contour.md.

Run with: uv run --with mpmath python <this-file>
This checks the new contour algebra; it does not certify OP asymptotics.
"""

import mpmath as mp


iv = mp.iv
iv.dps = 50
L = iv.mpf(3) / 5
alpha = iv.mpf(33) / 50
lam = 4 * iv.pi
c = alpha / lam
a4 = L**2 * c**2
a3 = -2 * L**3 * c + 4 * L**2 * c**2
a2 = L**4 - 4 * L**3 * c + 6 * L**2 * c**2 + 4 * c**2
a1 = -2 * L**3 * c + 4 * L**2 * c**2 - 8 * L * c + 8 * c**2
a0 = (L**2 + 4) * c**2


def polynomial(x):
    return (((a4 * x + a3) * x + a2) * x + a1) * x + a0


A, B, C, D = 4 * a4, 3 * a3, 2 * a2, a1
discriminant = (
    18 * A * B * C * D - 4 * B**3 * D + B**2 * C**2
    - 4 * A * C**3 - 27 * A**2 * D**2
)
assert iv.mpf('-0.00000296') < discriminant < iv.mpf('-0.00000295')
assert polynomial(iv.mpf(0)) > 0
assert polynomial(iv.mpf(1)) < 0

root0_bounds = ('.0493304864843', '.0493304864844')
root1_bounds = ('12.1489116172668', '12.1489116172670')
assert polynomial(iv.mpf(root0_bounds[0])) > 0
assert polynomial(iv.mpf(root0_bounds[1])) < 0
assert polynomial(iv.mpf(root1_bounds[0])) < 0
assert polynomial(iv.mpf(root1_bounds[1])) > 0
root0 = iv.mpf(root0_bounds)
root1 = iv.mpf(root1_bounds)

# Vieta determines the remaining conjugate pair without a numerical root solve.
real_w = (-a3 / a4 - root0 - root1) / 2
modulus_w_squared = a0 / (a4 * root0 * root1)
imag_w = iv.sqrt(modulus_w_squared - real_w**2)
r = iv.sqrt(modulus_w_squared)
w = iv.mpc(real_w, imag_w)
z = L - c * (w + 2 + 1 / w)

# Principal square root: its argument has positive real and imaginary parts.
q = L**2 - z**2
assert q.real > 0 and q.imag > 0
abs_q = iv.sqrt(q.real**2 + q.imag**2)
s = iv.mpc(iv.sqrt((abs_q + q.real) / 2), iv.sqrt((abs_q - q.real) / 2))
log_w = iv.mpc(iv.log(r), iv.atan2(imag_w, real_w))
branch_ratio = L * z * (w + 1) / (2 * s)
assert branch_ratio.real > iv.mpf('.99')

phase = lam * L - 2 * alpha * (1 + 1 / w + log_w) + lam * L * s
z_prime = -c * (1 - 1 / w**2)
second = -alpha * L * (w - 1) * (z / s + L**2 * (w + 1) * z_prime / s**3)
assert iv.mpf('8.10141972063') < phase.real < iv.mpf('8.10141972064')
assert iv.mpf('-.12141208114') < phase.imag < iv.mpf('-.12141208112')
assert iv.mpf('-.50') < second.real < iv.mpf('-.49')
assert iv.mpf('.52') < second.imag < iv.mpf('.53')
assert iv.mpf('-.19') < phase.imag / alpha < iv.mpf('-.18')

z0 = L - c * (r + 2 + 1 / r)
stem = lam * L - 2 * alpha * (1 + 1 / r + iv.log(r)) + lam * L * iv.sqrt(L**2 - z0**2)
jump = lam * z0 + lam * L * iv.sqrt(L**2 - z0**2)
ratio0 = L * z0 * (r + 1) / iv.sqrt(L**2 - z0**2)
assert iv.mpf('.24717') < z0 < iv.mpf('.24718')
assert iv.mpf('8.06435') < stem < iv.mpf('8.06436')
assert iv.mpf('7.22825') < jump < iv.mpf('7.22826')
assert iv.mpf('1.49') < ratio0 < iv.mpf('1.50')
window_s = 1 - z**2 / L**2
assert iv.sqrt(window_s.real**2 + window_s.imag**2) < iv.mpf('.85')

print('All finite contour inequalities passed.')
print('Saddle phase:', phase)
print('Angular second derivative:', second)
print('Void-stem action:', stem)
print('Weight-jump action:', jump)
