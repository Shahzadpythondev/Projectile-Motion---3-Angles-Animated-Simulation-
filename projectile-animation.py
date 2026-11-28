import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- Physics Setup ---
v0 = 50
g = 9.81
angles = [30, 45, 60]
colors = ['red', 'blue', 'green']

fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 300)
ax.set_ylim(0, 140)
ax.set_xlabel("Distance (m)", fontsize=12)
ax.set_ylabel("Height (m)", fontsize=12)
ax.set_title("Projectile Motion - 3 Angles Animation", fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3)

all_x = []
all_y = []
lines = []
points = []

for angle, color in zip(angles, colors):
    theta = np.radians(angle)
    t_total = 2 * v0 * np.sin(theta) / g
    t = np.linspace(0, t_total, 200)
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2
    all_x.append(x)
    all_y.append(y)
    line, = ax.plot([], [], color=color, lw=2, label=f"{angle}° - Range: {max(x):.1f}m")
    point, = ax.plot([], [], 'o', color=color, markersize=10, markeredgecolor='black')
    lines.append(line)
    points.append(point)

ax.legend(loc='upper right')

def update(frame):
    for i in range(len(angles)):
        idx = min(frame, len(all_x[i])-1)
        lines[i].set_data(all_x[i][:idx], all_y[i][:idx])
        points[i].set_data([all_x[i][idx]], [all_y[i][idx]])
    return lines + points

ani = FuncAnimation(fig, update, frames=200, interval=20, blit=True)

# GIF Save - Sab se zaroori line
ani.save("projectile_3_angles.gif", writer='pillow', fps=30)
print("GIF Ban Gayi!")

plt.tight_layout()
plt.show()