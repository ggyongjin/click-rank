import tkinter as tk
import ranking
import winter

dark = "#071f1e"
gold = "#ffda84"
pine = "#183e38"
muted = "#b3ccc3"
mint = "#a9e3cf"
window = tk.Tk()
window.title("진접고 클릭왕")
window.config(bg=dark)
window.attributes("-fullscreen", True)
scale = min(window.winfo_screenwidth() / 1040, window.winfo_screenheight() / 680)


def font(size):
    return ("맑은 고딕", -int(size * scale), "bold")


def clear(festive=True):
    global panel
    for item in window.winfo_children():
        item.destroy()
    if festive:
        winter.background(window, scale)
    panel = tk.Frame(window, bg=dark)
    panel.place(relx=0.5, rely=0.5, anchor="center")


def heading():
    title = tk.Frame(panel, bg=dark)
    title.pack()
    for word, color in [("진접고 ", "white"), ("클릭왕", gold)]:
        tk.Label(title, text=word, font=font(51), fg=color, bg=dark).pack(side="left")


def label(title, size, color="white"):
    item = tk.Label(panel, text=title, font=font(size), fg=color, bg=dark)
    item.pack(pady=int(6 * scale))
    return item


def button(title, action):
    tk.Button(panel, text=title, command=action, font=font(22), bg="#b32f40",
              activebackground="#912438", activeforeground="white", fg="white", relief="flat", bd=0,
              cursor="hand2").pack(fill="x", pady=int(10 * scale), ipady=int(8 * scale))


def entry(title):
    row = tk.Frame(panel, bg=pine)
    row.pack(fill="x", pady=int(8 * scale))
    tk.Label(row, text=title, font=font(17), bg=pine, fg=muted, width=7).pack(side="left")
    box = tk.Entry(row, font=font(23), bg=pine, fg="white", width=14, justify="center",
                   insertbackground=gold, relief="flat", highlightthickness=2,
                   highlightbackground=pine, highlightcolor=gold)
    box.config(validate="key", validatecommand=(check_length, "%P"))
    box.pack(fill="x", expand=True, ipady=int(10 * scale))
    return box


def valid(value):
    return len(value) <= 5


check_length = window.register(valid)


def game_screen(click):
    global timer, score, speed, pad, bar
    clear(False)
    timer = tk.Label(window, font=font(33), bg=dark, fg=gold)
    score = tk.Label(window, font=font(66), bg=dark, fg="white")
    speed = tk.Label(window, font=font(26), bg=dark, fg=mint)
    timer.place(relx=0.17, rely=0.095, anchor="center")
    score.place(relx=0.50, rely=0.095, anchor="center")
    speed.place(relx=0.83, rely=0.095, anchor="center")
    bar = tk.Frame(window, bg=gold)
    bar.place(relx=0.03, rely=0.19, relwidth=0.94, height=6)
    pad = tk.Canvas(window, bg=pine, cursor="hand2", highlightthickness=3,
                    highlightbackground=pine, highlightcolor=gold)
    pad.place(relx=0.03, rely=0.22, relwidth=0.94, relheight=0.74)
    pad.bind("<Button-1>", click)
    pad.bind("<Configure>", center_title)


def center_title(event):
    pad.delete("all")
    winter.decorate(pad, event.width, event.height, scale)
    pad.create_text(event.width / 2, event.height / 2, text="READY",
                    font=font(94), fill=muted, tags="title")


def show_time(elapsed, count):
    if elapsed < 0:
        score.config(text=int(-elapsed) + 1)
        return
    score.config(text=count)
    timer.config(text=f"{5 - elapsed:.2f}초")
    bar.place_configure(relwidth=0.94 * (5 - elapsed) / 5)
    if pad.itemcget("title", "text") == "READY":
        pad.config(highlightbackground=gold)
        pad.itemconfig("title", text="CLICK!", fill=gold)
    speed.config(text=f"{count / elapsed:.1f} CPS" if elapsed >= 0.25 else "CPS")


def board(scores):
    panel.place(relx=0.235)
    table = tk.Canvas(window, width=500 * scale, height=594 * scale, bg="#102f2c", highlightthickness=0)
    table.place(relx=0.712, rely=0.5, anchor="center")

    def write(x, y, title, size, color):
        table.create_text(x, y, text=title, font=font(size), fill=color)

    write(84, 38, "TOP 10", 30, gold)
    winter.gift(table)
    columns = [50, 132, 244, 352, 435]
    for x, title in zip(columns, ["순위", "학번", "이름", "클릭", "CPS"]):
        write(x, 82, title, 15, muted)

    players = sorted(scores, key=scores.get, reverse=True)
    medals = {1: "#ffdb76", 2: "#c6daff", 3: "#ffab86"}
    for i in range(10):
        y = 121 + i * 48
        table.create_rectangle(17, y - 21, 483, y + 21, fill=pine, outline="")
        if i >= len(players):
            write(50, y, i + 1, 18, muted)
            continue
        player = players[i]
        number, _, name = player.rpartition(",")
        best = scores[player]
        place = ranking.rank(scores, best)
        color = medals.get(place, muted)
        if place == 1:
            table.create_rectangle(17, y - 21, 483, y + 21, fill="#66313b", outline="")
        table.create_rectangle(17, y - 21, 21, y + 21, fill=color, outline="")
        write(50, y, place, 21, color)
        write(132, y, number or "—", 17, muted)
        write(244, y, name, 18, "white")
        write(352, y, best, 22, gold)
        write(435, y, f"({best / 5:.1f})", 16, mint)

    table.scale("all", 0, 0, scale, scale)
