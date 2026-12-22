from tkinter import messagebox
import game
import ranking
import view


def start():
    number = number_box.get()
    name = name_box.get()
    if not number.isdecimal() or not name.isalpha() or len(number) > 5 or len(name) > 5:
        messagebox.showinfo("입력 확인", "학번은 숫자, 이름은 문자로 입력해 주세요.")
        return

    player = number + "," + name
    if player in scores:
        if not messagebox.askyesno("기록 확인", "이미 기록이 있어요. 본인인가요?"):
            return
    game.play(player, result)


def result(player, count):
    scores, message = ranking.record(player, count)
    view.clear()
    view.board(scores)
    view.label(player.replace(",", "   "), 25, view.mint)
    view.label(f"{count}회", 78)
    view.label(f"{count / 5:.1f} CPS", 32, view.gold)
    if player in scores:
        best = scores[player]
        place = ranking.rank(scores, best)
        view.label(f"개인 최고 {best}회   /   전체 {place}위", 21)
    view.label(message, 20, view.gold)
    view.window.after(800, buttons, player)


def buttons(player):
    view.button("다시 하기", lambda: game.play(player, result))
    view.button("다음 참가자", home)


def home():
    global number_box, name_box, scores
    view.clear()
    try:
        scores = ranking.load()
    except (OSError, UnicodeError):
        scores = {}
        messagebox.showerror("파일 오류", "ranking.txt를 읽을 수 없어요.")
    view.board(scores)
    view.heading()
    number_box = view.entry("학번")
    name_box = view.entry("이름")
    view.button("게임 시작   →", start)
    number_box.focus_set()


home()
view.window.mainloop()
