import tkinter as tk
from tkinter import ttk
import math

WIDTH = 600
HEIGHT = 600
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
SCALE = 120


phi = (1 + math.sqrt(5)) / 2

vertices = [
    (-1,  phi,  0),
    ( 1,  phi,  0),
    (-1, -phi,  0),
    ( 1, -phi,  0),

    ( 0, -1,  phi),
    ( 0,  1,  phi),
    ( 0, -1, -phi),
    ( 0,  1, -phi),

    ( phi,  0, -1),
    ( phi,  0,  1),
    (-phi,  0, -1),
    (-phi,  0,  1),
]

edges = [
    (0,1),(0,5),(0,7),(0,10),(0,11),
    (1,5),(1,7),(1,8),(1,9),
    (2,3),(2,4),(2,6),(2,10),(2,11),
    (3,4),(3,6),(3,8),(3,9),
    (4,5),(4,9),(4,11),
    (5,9),(5,11),
    (6,7),(6,8),(6,10),
    (7,8),(7,10),
    (8,9),
    (10,11)
]

def rotate(point, ax, ay):
    x, y, z = point

    cos_y = math.cos(ay)
    sin_y = math.sin(ay)
    x, z = x * cos_y + z * sin_y, -x * sin_y + z * cos_y

    cos_x = math.cos(ax)
    sin_x = math.sin(ax)
    y, z = y * cos_x - z * sin_x, y * sin_x + z * cos_x

    return x, y, z

def orthographic(point):
    x, y, _ = point
    return CENTER_X + x * SCALE, CENTER_Y - y * SCALE

def perspective(point, d=4):
    x, y, z = point
    factor = d / (d + z)
    return (
        CENTER_X + x * SCALE * factor,
        CENTER_Y - y * SCALE * factor
    )

class IcosahedronApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Икосаэдр – каркас")

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
        self.canvas.pack()

        self.projection = "ortho"
        self.ax = 0
        self.ay = 0

        frame = tk.Frame(root)
        frame.pack()

        ttk.Button(frame, text="Ортогональная", command=self.set_ortho).pack(side=tk.LEFT)
        ttk.Button(frame, text="Центральная", command=self.set_persp).pack(side=tk.LEFT)
        ttk.Button(frame, text="Вращать", command=self.animate).pack(side=tk.LEFT)

        self.draw()

    def set_ortho(self):
        self.projection = "ortho"
        self.draw()

    def set_persp(self):
        self.projection = "persp"
        self.draw()

    def draw(self):
        self.canvas.delete("all")

        rotated = [rotate(v, self.ax, self.ay) for v in vertices]

        if self.projection == "ortho":
            projected = [orthographic(v) for v in rotated]
        else:
            projected = [perspective(v) for v in rotated]

        for a, b in edges:
            x1, y1 = projected[a]
            x2, y2 = projected[b]
            self.canvas.create_line(x1, y1, x2, y2)

    def animate(self):
        self.ax += 0.05
        self.ay += 0.05
        self.draw()
        self.root.after(50, self.animate)

root = tk.Tk()
app = IcosahedronApp(root)
root.mainloop()
