import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

A = np.array([[2, 3, 4],
              [4, 5, 6]], dtype=float)

class subspc_viz:
    def __init__(self, A):
        self.A = np.asarray(A, dtype=float)

        self.fig, self.ax = plt.subplots(figsize=(10, 7))
        self.fig.patch.set_facecolor("#f5f5f5")
        self.ax.set_facecolor("white")
        self.ax.set_title("Subspace / Linear System View", fontsize=12)
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.grid(True, linestyle="--", alpha=0.35)
        self.ax.axhline(0, color="black", linewidth=0.8, alpha=0.5)
        self.ax.axvline(0, color="black", linewidth=0.8, alpha=0.5)
        self.ax.set_aspect("equal", adjustable="box")

        # Good slider positions: right side, separated vertically
        self.slider1_ax = self.fig.add_axes([0.72, 0.68, 0.22, 0.08])
        self.slider2_ax = self.fig.add_axes([0.72, 0.52, 0.22, 0.08])

        self.slider1 = Slider(
            ax=self.slider1_ax,
            label="b1",
            valmin=-2,
            valmax=2,
            valinit=0.2,
            valstep=0.1
        )
        self.slider2 = Slider(
            ax=self.slider2_ax,
            label="b2",
            valmin=-2,
            valmax=2,
            valinit=0.2,
            valstep=0.1
        )

        self.slider1.on_changed(self.slider_update)
        self.slider2.on_changed(self.slider_update)

        self.fig.subplots_adjust(left=0.08, right=0.68, bottom=0.12, top=0.90)

        self.plot(np.array([0.2, 0.2], dtype=float))

    def arrow(self, vec, color="tab:blue", label=""):
        vec = np.asarray(vec, dtype=float)
        self.ax.quiver(
                      0, 0,
                      vec[0], vec[1],
                      angles="xy", scale_units="xy", scale=1,
                      color=color, alpha=0.8
                      )
        if label:
            self.ax.text(vec[0] + 0.08, vec[1] + 0.08, label,
                         fontsize=9, color=color)

    def auto_limits(self, vectors):
        points = []
        for v in vectors:
            v = np.asarray(v, dtype=float)
            if v.size >= 2:
                points.append(v[:2])

        if len(points) == 0:
            self.ax.set_xlim(-2, 2)
            self.ax.set_ylim(-2, 2)
            return

        pts = np.asarray(points, dtype=float)
        xs = pts[:, 0]
        ys = pts[:, 1]

        x_min, x_max = np.min(xs), np.max(xs)
        y_min, y_max = np.min(ys), np.max(ys)

        x_pad = max(0.5, (x_max - x_min) * 0.25 if x_max != x_min else 0.5)
        y_pad = max(0.5, (y_max - y_min) * 0.25 if y_max != y_min else 0.5)

        self.ax.set_xlim(x_min - x_pad, x_max + x_pad)
        self.ax.set_ylim(y_min - y_pad, y_max + y_pad)

    def plot(self, b_vec):
        b_vec = np.asarray(b_vec, dtype=float)

        self.ax.clear()
        self.ax.set_facecolor("white")
        self.ax.set_title("Subspace / Linear System View", fontsize=12)
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.grid(True, linestyle="--", alpha=0.35)
        self.ax.axhline(0, color="black", linewidth=0.8, alpha=0.5)
        self.ax.axvline(0, color="black", linewidth=0.8, alpha=0.5)
        self.ax.set_aspect("equal", adjustable="box")

        vectors = []

        # Draw column vectors of A
        for i in range(self.A.shape[1]):
            v = self.A[:, i]
            self.arrow(v, color="tab:blue", label=f"c{i+1}")
            vectors.append(v)

        # Draw b vector
        self.arrow(b_vec, color="tab:orange", label="b")
        vectors.append(b_vec)

        rank_A = np.linalg.matrix_rank(self.A)
        rank_Ab = np.linalg.matrix_rank(np.column_stack((self.A, b_vec)))

        if rank_A < rank_Ab:
            self.ax.text(
                         0.5, 0.97, 
                         "No solution",
                         transform=self.ax.transAxes, ha="center", va="top",
                         color="red", fontsize=11, fontweight="bold")

        elif rank_A == rank_Ab:
            try:
                if self.A.shape[0] == self.A.shape[1]:
                    x = np.linalg.solve(self.A, b_vec)
                else:
                    x = np.linalg.lstsq(self.A, b_vec, rcond=None)[0]

                x2d = np.asarray(x[:2], dtype=float)
                self.arrow(x2d, color="tab:green", label="x")
                vectors.append(x2d)

            except np.linalg.LinAlgError:
                self.ax.text(0.5, 0.97, "Singular matrix",
                             transform=self.ax.transAxes, ha="center", va="top",
                             color="red", fontsize=11, fontweight="bold")

        else:
            self.ax.text(0.5, 0.97, "Infinitely many solutions",
                         transform=self.ax.transAxes, ha="center", va="top",
                         color="darkgreen", fontsize=11, fontweight="bold")

        self.auto_limits(vectors)
        self.fig.canvas.draw_idle()


    def slider_update(self, val):
        b_vec = np.array([self.slider1.val, self.slider2.val], dtype=float)
        self.plot(b_vec)

viz = subspc_viz(A)
plt.show()