import numpy as np
import matplotlib.pyplot as plt

# ==========================
# PARÂMETROS
# ==========================
R = 1.5
N = 100

# ==========================
# 1) INTEGRAL DA DIVERGÊNCIA
# ==========================

x = np.linspace(-R, R, N)
y = np.linspace(-R, R, N)
z = np.linspace(-R, R, N)

dx = x[1] - x[0]

X, Y, Z = np.meshgrid(x, y, z)

inside = X**2 + Y**2 + Z**2 <= R**2

divF = 3  # divergência constante

volume_integral = np.sum(divF * inside) * dx**3

# ==========================
# 2) FLUXO NA SUPERFÍCIE
# ==========================

theta = np.linspace(0, np.pi, 80)
phi = np.linspace(0, 2*np.pi, 80)

dtheta = theta[1] - theta[0]
dphi = phi[1] - phi[0]

flux = 0

for t in theta:
    for p in phi:
        x_s = R*np.sin(t)*np.cos(p)
        y_s = R*np.sin(t)*np.sin(p)
        z_s = R*np.cos(t)

        Fx, Fy, Fz = x_s, y_s, z_s

        nx = x_s / R
        ny = y_s / R
        nz = z_s / R

        dS = R**2 * np.sin(t) * dtheta * dphi

        flux += (Fx*nx + Fy*ny + Fz*nz) * dS

# ==========================
# 3) VALOR ANALÍTICO
# ==========================

analitico = 4 * np.pi * R**3

# ==========================
# 4) RESULTADOS NA CLI
# ==========================

print("\n==== VERIFICAÇÃO DO TEOREMA DE GAUSS ====\n")
print("Integral da divergência (volume):", volume_integral)
print("Fluxo pela superfície:", flux)
print("Valor analítico esperado:", analitico)
print("Diferença (volume - superfície):", abs(volume_integral - flux))

# ==========================
# 5) VISUALIZAÇÃO 3D
# ==========================

fig = plt.figure()
ax = fig.add_subplot(projection='3d')

# Campo vetorial (malha reduzida)
xv = np.linspace(-2, 2, 6)
yv = np.linspace(-2, 2, 6)
zv = np.linspace(-2, 2, 6)

Xv, Yv, Zv = np.meshgrid(xv, yv, zv)

ax.quiver(Xv, Yv, Zv, Xv, Yv, Zv, length=0.4, normalize=True)

# Superfície da esfera
theta_g = np.linspace(0, np.pi, 30)
phi_g = np.linspace(0, 2*np.pi, 30)

theta_g, phi_g = np.meshgrid(theta_g, phi_g)

xs = R*np.sin(theta_g)*np.cos(phi_g)
ys = R*np.sin(theta_g)*np.sin(phi_g)
zs = R*np.cos(theta_g)

ax.plot_surface(xs, ys, zs, alpha=0.3)

ax.set_box_aspect([1,1,1])
ax.set_title("Verificação Numérica do Teorema de Gauss\nF(x,y,z) = (x,y,z)")

plt.show()
