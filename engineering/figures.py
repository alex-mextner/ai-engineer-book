"""Diagrams for the six case studies."""

from foundation.figures import block, label, line, teal, warm, bg, hot, ink, blue

white = "#FFFFFF"


def channel(c, w, h):
    for j, t in enumerate(("Источник", "Канал", "Документы", "Склад")):
        label(c, 44 + j * 92, 155, t, 9, ink, True)
    for i, (term, p, a, b) in enumerate(
        [
            ("срок", 0.98, 0.6, 0.01),
            ("сток", 0.015, 0.3, 0.98),
            ("урок", 0.01, 0.1, 0.01),
        ]
    ):
        y = 117 - i * 35
        for k, v in enumerate([term, p, f"{a * p:.5f}", f"{b * p:.5f}"]):
            win = k == i + 2
            block(
                c,
                3 + 92 * k,
                y,
                82,
                26,
                str(v),
                teal if win else bg,
                white if win else ink,
            )
    label(
        c, 183, 17, "Вес слова = частота в теме × шанс увидеть «срок»", 10, teal, True
    )


def plan(c, w, h):
    for i, (a, b, d) in enumerate(
        [
            ("A   май", "x   x   y", "2"),
            ("B   май", "x   y   z", "3"),
            ("C   апрель", "x   y", "—"),
        ]
    ):
        y = 145 - i * 36
        block(c, 0, y, 84, 26, a)
        line(c, 87, y + 13, 114, y + 13)
        block(c, 118, y, 100, 26, b)
        line(c, 221, y + 13, 249, y + 13)
        block(
            c,
            253,
            y,
            110,
            26,
            ("Разных   " + d if i < 2 else "Вне периода"),
            [teal, bg, hot][i],
            [white, ink, warm][i],
        )
    block(c, 0, 14, 171, 34, "Ровно две   →   A", teal, white)
    block(c, 184, 14, 179, 34, "Хотя бы две   →   A, B")


def votes(c, w, h):
    for i, t in enumerate(["Просят", "Получен", "Не получен", "Не нужен"]):
        label(c, 83 + i * 79, 199, t, 9, ink, True)
    for j, row in enumerate(
        ["1---", "-0--", "---0", "-01-", "-0--", "1---", "1---", "10--", "----", "----"]
    ):
        y = 177 - j * 19
        label(c, 20, y + 5, j + 1, 8)
        for i, ch in enumerate(row):
            block(
                c,
                46 + i * 79,
                y,
                74,
                16,
                ch if ch != "-" else "·",
                {"1": warm, "0": teal, "-": bg}[ch],
                ink if ch == "-" else white,
                8,
            )


def pairs(c, w, h):
    label(
        c, 183, 158, "Один квадрат — один документ с изменившимся исходом", 9, ink, True
    )
    for i, (a, b) in enumerate([(3, 0), (9, 6)]):
        y = 102 - 65 * i
        for k in range(a + b):
            block(
                c,
                6 + k * 24,
                y,
                21,
                21,
                "+" if k < a else "−",
                teal if k < a else warm,
                white,
            )
        label(
            c,
            6,
            y - 16,
            f"Исправлено {a}    /    Сломано {b}    /    Итого +3",
            9,
            ink,
            True,
            False,
        )


def trace(c, w, h):
    for i, t in enumerate(["payment amunt", "payment amount"]):
        block(c, 0, 140 - i * 40, 126, 30, t)
        line(c, 128, 155 - i * 40, 161, 135)
    block(c, 165, 120, 127, 30, "Левенштейн", blue, white)
    line(c, 295, 135, 321, 135)
    block(c, 324, 120, 41, 30, "1", teal, white, 12)
    line(c, 0, 85, 365, 85, ink, 0.6, False)
    block(c, 0, 31, 126, 32, "3691 + 2000")
    line(c, 128, 47, 161, 47)
    block(c, 165, 31, 127, 32, "Сравнить с 5692")
    line(c, 295, 47, 321, 47)
    block(c, 324, 31, 41, 32, "≠", hot, warm, 14)


def judge(c, w, h):
    block(c, 101, 158, 164, 26, "5000 предложений", ink, white)
    for i, (vote, a, b) in enumerate([("Да", 3595, 8), ("Нет", 1155, 242)]):
        x = 4 + 186 * i
        line(c, 183, 155, x + 85, 123)
        block(c, x, 93, 170, 26, f"{vote}   /   {a + b}", blue, white)
        block(c, x, 55, 170, 28, f"Верная очередь    {a}", bg, teal)
        block(c, x, 17, 170, 28, f"Ошибка    {b}", hot, warm)


FIGS = {
    "engChannel": (172, channel),
    "engPlan": (182, plan),
    "engVotes": (216, votes),
    "engPairs": (175, pairs),
    "engTrace": (186, trace),
    "engJudge": (195, judge),
}
