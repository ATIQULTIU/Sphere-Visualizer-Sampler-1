import math
from dataclasses import dataclass
from typing import Tuple, List, Optional, Iterable

try:
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
except ImportError:
    plt = None

@dataclass
class Sphere:
    radius: float = 1.0
    center: Tuple[float, float, float] = (0.0, 0.0, 0.0)

    def __post_init__(self):
        if self.radius <= 0:
            raise ValueError("Radius must be positive.")

    def volume(self) -> float:
        return 4/3 * math.pi * self.radius ** 3

    def surface_area(self) -> float:
        return 4 * math.pi * self.radius ** 2

    def sample_fibonacci(self, n: int) -> List[Tuple[float, float, float]]:
        if n <= 0:
            return []
        points = []
        phi = math.pi * (3 - math.sqrt(5))
        for i in range(n):
            y = 1 - (i / (n - 1)) * 2
            radius_xy = math.sqrt(max(0, 1 - y*y))
            angle = phi * i
            x = math.cos(angle) * radius_xy
            z = math.sin(angle) * radius_xy
            points.append((
                self.center[0] + self.radius * x,
                self.center[1] + self.radius * z,
                self.center[2] + self.radius * y
            ))
        return points

    def plot(self, points: Optional[List[Tuple[float, float, float]]] = None):
        if plt is None:
            print("Matplotlib not installed. Cannot plot.")
            return
        fig = plt.figure(figsize=(6,6))
        ax = fig.add_subplot(111, projection='3d')

        # Plot sampled points
        if points:
            xs, ys, zs = zip(*points)
            ax.scatter(xs, ys, zs, color='r', s=20)
        
        # Plot sphere wireframe
        u = [i * math.pi/20 for i in range(21)]
        v = [i * 2*math.pi/40 for i in range(41)]
        for theta in u:
            x = [self.radius*math.sin(theta)*math.cos(phi)+self.center[0] for phi in v]
            y = [self.radius*math.sin(theta)*math.sin(phi)+self.center[1] for phi in v]
            z = [self.radius*math.cos(theta)+self.center[2] for _ in v]
            ax.plot(x, y, z, color='b', alpha=0.3)

        ax.set_box_aspect([1,1,1])
        ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
        plt.show()


# ----------------- Run Example -----------------

if __name__ == "__main__":
    radius = float(input("Enter sphere radius: "))
    n_points = int(input("Enter number of sample points: "))

    s = Sphere(radius=radius)
    print(f"Sphere Volume: {s.volume():.3f}")
    print(f"Sphere Surface Area: {s.surface_area():.3f}")

    points = s.sample_fibonacci(n_points)
    print(f"Sampled {len(points)} points on the sphere surface.")

    save_csv = input("Save points to CSV? (y/n): ").lower()
    if save_csv == 'y':
        filename = input("Enter filename (example: points.csv): ")
        with open(filename, 'w') as f:
            for p in points:
                f.write(f"{p[0]},{p[1]},{p[2]}\n")
        print(f"Saved points to {filename}.")

    do_plot = input("Plot the sphere? (y/n): ").lower()
    if do_plot == 'y':
        s.plot(points)
