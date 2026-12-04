import numpy as np
import matplotlib.pyplot as plt

# Each column is a vertex of the letter N
D = np.array([
    [0, 0.5, 0.5, 6, 6, 5.5, 5.5, 0],
    [0, 0, 6.42, 0, 8, 8, 1.58, 8]
])

A = np.array([[1, 0.25], [0, 1]])  # shear
S = np.array([[0.75, 0], [0, 1]])  # scale x by 0.75

AD = A @ D
SAD = S @ AD  # shear first, then scale

print("합성행렬:\n", S @ A)
print("변환된 좌표:\n", np.round(SAD, 4))

fig, axes = plt.subplots(1, 3, figsize=(12, 5))
titles = ["Original N", "Sheared N", "Sheared + x scaled to 75%"]

for ax, points, title in zip(axes, [D, AD, SAD], titles):
    ax.fill(points[0], points[1], color="lightpink", edgecolor="tab:blue")
    ax.set_xlim(-1, 9)
    ax.set_ylim(-1, 9)
    ax.set_aspect("equal")
    ax.set_title(title)

plt.tight_layout()
plt.savefig("practice7.png")
plt.show()
