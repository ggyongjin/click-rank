from pathlib import Path

file = Path(__file__).with_name("ranking.txt")


def load():
    scores = {}
    if file.exists():
        for line in file.read_text(encoding="utf-8-sig").splitlines():
            player, comma, value = line.rpartition(",")
            if player and comma and value.isdecimal() and len(value) <= 9:
                scores[player] = max(scores.get(player, 0), int(value))
    return scores


def record(player, count):
    try:
        scores = load()
        if player in scores and scores[player] >= count:
            return scores, "최고 기록 유지"
        message = "개인 신기록!" if player in scores else "첫 기록 등록!"
        scores[player] = count
        temp = file.with_suffix(".tmp")
        with temp.open("w", encoding="utf-8") as output:
            for key, best in scores.items():
                output.write(f"{key},{best}\n")
        temp.replace(file)
        return scores, message
    except (OSError, UnicodeError):
        return {}, "저장 실패! ranking.txt를 확인해 주세요"


def rank(scores, count):
    place = 1
    for best in scores.values():
        if best > count:
            place += 1
    return place
