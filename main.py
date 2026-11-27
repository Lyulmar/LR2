import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


L = 1.0
g = 9.81
alpha = np.radians(60)
omega = 2.0
dt = 0.02
n = 500

# угол по Эйлеру
theta = np.zeros(n)
theta[0] = alpha
w = omega
for i in range(1, n):
    w += -(g / L) * np.sin(theta[i-1]) * dt
    theta[i] = theta[i-1] + w * dt

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(-1.3*L, 1.3*L)
ax.set_ylim(-1.3*L, 1.1*L)
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)

line, = ax.plot([], [], '-', lw=2)
ball, = ax.plot([], [], 'o', ms=14)
ax.plot(0, 0, 'ks', ms=6)

def update(i):
    x = L * np.sin(theta[i])
    y = -L * np.cos(theta[i])
    line.set_data([0, x], [0, y])
    ball.set_data([x], [y])
    return line, ball

anim = FuncAnimation(fig, update, frames=n, interval=dt*1000, blit=True)
plt.show()