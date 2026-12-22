import time
import view


def click(event):
    global count
    elapsed = time.monotonic() - start
    if 0 <= elapsed < 5:
        count += 1


def update(player, result):
    elapsed = time.monotonic() - start
    if elapsed >= 5:
        result(player, count)
        return
    view.show_time(elapsed, count)
    view.window.after(16, update, player, result)


def play(player, result):
    global count, start
    view.game_screen(click)
    count = 0
    start = time.monotonic() + 3
    update(player, result)
