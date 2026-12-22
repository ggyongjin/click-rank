import tkinter as tk
from random import Random


def tree(canvas, x, y, size):
    for i in range(3):
        top = y - size * (0.57 + i * 0.21)
        width = size * (0.35 - i * 0.055)
        base = y - size * i * 0.23
        canvas.create_polygon(x, top, x-width, base, x+width, base, fill="#276654")
        canvas.create_polygon(x, top, x-width, base, x-width*0.4, base-size*0.13,
                              x, base-size*0.08, x+width*0.5, base-size*0.16,
                              x+width, base, fill="#c2e1d5")


def decorate(canvas, w, h, scale):
    rng = Random(25)
    for i in range(90):
        x, y = rng.random() * w, rng.random() * h
        if 0.24 * w < x < 0.76 * w and 0.32 * h < y < 0.68 * h:
            continue
        r = rng.choice([1, 1.5, 2]) * scale
        canvas.create_oval(x-r, y-r, x+r, y+r, fill="#65988b", outline="")

    last_x, last_y = 0, 6 * scale
    for i in range(4):
        left = w * i / 4
        for j in range(12):
            x = left + j * w / 48
            y = (6 + j * (12 - j) * 0.51) * scale
            canvas.create_line(last_x, last_y, x, y, fill="#739583", width=2*scale)
            last_x, last_y = x, y
            color = ["#ffcf66", "#ff7277", "#fff0bc", "#74dfb7"][j % 4]
            canvas.create_line(x, y, x, y+6*scale, fill="#739583", width=2*scale)
            canvas.create_oval(x-4*scale, y+4*scale, x+4*scale, y+14*scale, fill=color, outline="")

    canvas.create_line(last_x, last_y, w, 6 * scale, fill="#739583", width=2*scale)
    for side in [0, w]:
        direction = 1 if side == 0 else -1
        for x, size in [(92, 53), (24, 99), (61, 76)]:
            tree(canvas, side + direction*x*scale, h, size*scale)
    canvas.create_polygon(0, h-17*scale, w*0.35, h-4*scale, w*0.68, h-13*scale,
                          w, h-18*scale, w, h, 0, h, fill="#daede3")


def background(window, scale):
    layer = tk.Canvas(window, bg=window["bg"], highlightthickness=0)
    layer.place(relwidth=1, relheight=1)
    decorate(layer, window.winfo_screenwidth(), window.winfo_screenheight(), scale)


def gift(canvas):
    for x in [436, 450]:
        canvas.create_oval(x, 14, x+14, 28, outline="#ffda84", width=3)
    canvas.create_rectangle(432, 30, 468, 56, fill="#bc3745", outline="")
    canvas.create_rectangle(429, 26, 471, 35, fill="#ee5661", outline="")
    canvas.create_rectangle(446, 26, 454, 56, fill="#ffda84", outline="")
