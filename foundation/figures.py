"""Vector illustrations for the nine introductory chapters."""

from reportlab.lib.colors import HexColor as C
import math

ink = "#112839"
teal = "#007264"
warm = "#B1401E"
bg = "#EDF3F1"
hot = "#FBE3D7"
blue = "#315699"


def label(c, x, y, text, size=9, col=ink, bold=False, center=True):
    c.setFillColor(C(col))
    c.setFont("B" if bold else "R", size)
    (c.drawCentredString if center else c.drawString)(x, y, str(text))


def block(c, x, y, w, h, t, a=bg, b=ink, size=9):
    c.setFillColor(C(a))
    c.roundRect(x, y, w, h, 4, stroke=0, fill=1)
    label(c, x + w / 2, y + h / 2 - size * 0.34, t, size, b, True)


def line(c, x, y, u, v, color=teal, wide=1, arrow=True):
    c.setStrokeColor(C(color))
    c.setLineWidth(wide)
    c.line(x, y, u, v)
    if arrow:
        a = math.atan2(v - y, u - x)
        c.setLineWidth(1.25)
        for t in [-0.55, 0.55]:
            c.line(u, v, u - 5 * math.cos(a + t), v - 5 * math.sin(a + t))


def facts(c, w, h):
    label(c, 3, 166, "Выписка", 10, ink, True, False)
    label(c, 200, 166, "Факт в центах", 10, ink, True, False)
    for i, (a, b) in enumerate(
        [
            ("Check   $4100", "Вне расчёта"),
            ("Paid   $56.92", "claim   5692"),
            ("99214    $36.91", "line 1   3691"),
            ("85025   $20.00", "line 2   2000"),
        ]
    ):
        y = 129 - 30 * i
        block(c, 0, y, 132, 24, a)
        line(c, 135, y + 12, 194, y + 12, ink)
        block(
            c,
            199,
            y,
            140,
            24,
            b,
            *([(bg, ink), (teal, "#FFFFFF"), (bg, teal), (bg, teal)][i]),
        )
    line(c, 341, 81, 358, 81, teal, 1, False)
    line(c, 341, 51, 358, 51, teal, 1, False)
    line(c, 358, 81, 358, 24, teal, 1, False)
    line(c, 358, 24, 343, 18)
    block(c, 0, 2, 340, 25, "5692 − (3691 + 2000) = 1 цент", hot, warm, 10)


def chars(c, w, h):
    for i, (s, units) in enumerate(
        [
            ("Кодовые точки", [1, 1, 1, 1, 1, 1]),
            ("UTF-16", [2, 1, 1, 1, 1, 1]),
            ("UTF-8", [4, 1, 1, 1, 1, 1]),
        ]
    ):
        y = 124 - 49 * i
        label(c, 0, y + 6, s, 8.5, ink, True, False)
        x = 100
        for j, n in enumerate(units):
            label(c, x, y - 10, sum(units[:j]), 7.7)
            block(
                c,
                x,
                y,
                n * 29 - 2,
                24,
                ["лупа", "·", "P", "a", "i", "d"][j],
                teal if j == 2 else bg,
                "#FFFFFF" if j == 2 else ink,
                8,
            )
            x += 29 * n
        label(c, x, y - 10, sum(units), 7.7)


def trie(c, w, h):
    coords = {
        "": (17, 84),
        "u": (64, 128),
        "un": (113, 128),
        "unp": (167, 128),
        "unpa": (229, 128),
        "unpay": (315, 128),
        "p": (96, 38),
        "pa": (229, 38),
        "pay": (315, 38),
    }
    for k, (x, y) in coords.items():
        if not k or k == "unpay":
            continue
        a, b = coords[k[:-1]]
        line(c, a + 16, b, x - 18, y, ink)
    for k, (x, y) in coords.items():
        if k == "unpay":
            continue
        block(
            c,
            x - 16,
            y - 12,
            34,
            24,
            k or "ø",
            teal if k == "pay" else bg,
            "#FFFFFF" if k == "pay" else ink,
            8,
        )
    c.setDash(4, 2)
    line(c, 230, 114, 230, 53, warm, 1.5)
    c.setDash()
    label(c, 239, 83, "суффикс", 8, warm, True, False)
    label(c, 271, 48, "y", 9)
    label(
        c,
        17,
        10,
        "Буква y остаётся непрочитанной до перехода в pa.",
        8.5,
        ink,
        False,
        False,
    )


def edit(c, w, h):
    a, b = "amunt", "amount"
    d = [list(range(7))]
    for i, ch in enumerate(a, 1):
        r = [i]
        for j, t in enumerate(b, 1):
            r.append(min(d[-1][j] + 1, r[-1] + 1, d[-1][j - 1] + (ch != t)))
        d.append(r)
    for i, r in enumerate(d):
        y = 138 - 23 * i
        label(c, 13, y + 6, ("ø" + a)[i], 10, teal, True)
        for j, v in enumerate(r):
            x = 27 + 25 * j
            if i == 0:
                label(c, x + 11, 166, ("ø" + b)[j], 10, teal, True)
            path = (i <= 2 and i == j) or (i >= 2 and i + 1 == j)
            block(
                c,
                x,
                y,
                22,
                20,
                v,
                warm if (i, j) == (2, 3) else teal if path else bg,
                "#FFFFFF" if path else ink,
            )
    for j, t in enumerate(["a", "m", "·", "u", "n", "t"]):
        block(c, 210 + j * 25, 113, 22, 21, t, hot if j == 2 else bg)
        block(c, 210 + j * 25, 81, 22, 21, b[j], hot if j == 2 else bg)
    label(c, 284, 58, "Одна вставка", 10, warm, True)
    label(c, 284, 39, "Вход остаётся прежним.", 8)


def intent(c, w, h):
    for x, k, wid, col in [
        (0, "Перенеси", 87, teal),
        (90, "встречу", 69, blue),
        (162, "с Леной", 76, blue),
        (241, "на пятницу", 121, warm),
    ]:
        block(c, x, 125, wid, 29, k, col, "#FFFFFF", 9)
    for i, (x, t, u) in enumerate(
        [
            (43, "Действие", "Перенос"),
            (163, "Объект", "Которая из двух?"),
            (300, "Дата", "Какое число?"),
        ]
    ):
        line(c, x, 120, x, 98)
        label(c, x, 82, t, 10, ink, True)
        label(c, x, 61, u, 8.6)
    block(c, 6, 9, 352, 26, "До уточнения событие в календаре не меняем.", bg, teal)


def vite(c, w, h):
    for i in range(3):
        for j, y in enumerate([111, 42]):
            for k, v in enumerate([111, 42]):
                line(
                    c,
                    69 + i * 89,
                    y,
                    112 + i * 89,
                    v,
                    teal
                    if (i, j, k) in [(0, 0, 0), (1, 0, 0), (2, 0, 1)]
                    else "#ABBABB",
                    2 if (i, j, k) in [(0, 0, 0), (1, 0, 0), (2, 0, 1)] else 0.6,
                )
    for i, (token, F, V) in enumerate(
        [("Claim", 3, 0), ("Paid", 4, 4.4), ("Amount", 6, 4.4), ("56.92", 6, 10)]
    ):
        x = 24 + 89 * i
        label(c, x + 21, 149, token, 9, ink, True)
        for j, n in enumerate([F, V]):
            best = j == (i == 3)
            block(
                c,
                x,
                99 - 69 * j,
                42,
                24,
                round(n, 1),
                teal if best else bg,
                "#FFFFFF" if best else ink,
            )
    label(c, 7, 109, "F", 10, ink, True)
    label(c, 7, 39, "V", 10, ink, True)
    label(c, 182, 8, "В клетках — накопленные оценки, цветом выделен лучший путь.", 8)


def crf(c, w, h):
    block(c, 2, 122, 102, 32, "Признаки")
    block(c, 138, 122, 100, 32, "Эмиссии E")
    line(c, 107, 138, 135, 138)
    block(c, 267, 122, 95, 32, "Переходы A")
    for x in (187, 315):
        line(c, x, 118, 188, 94)
    block(c, 113, 63, 150, 29, "Сумма по пути", ink, "#FFFFFF")
    line(c, 139, 60, 80, 40)
    line(c, 242, 60, 285, 40)
    block(c, 0, 7, 168, 31, "max  →  декодирование", teal, "#FFFFFF", 9)
    block(c, 197, 7, 169, 31, "logsumexp  →  обучение", blue, "#FFFFFF", 9)


def split(c, w, h):
    for k in range(2):
        label(
            c,
            2,
            155 - 86 * k,
            ["Случайное деление страниц", "Тест на незнакомом портале"][k],
            10,
            ink,
            True,
            False,
        )
        for i in range(12):
            test = i in ([2, 6, 10] if not k else [9, 10, 11])
            block(
                c,
                i * 30,
                113 - 86 * k,
                27,
                30,
                "ABCD"[i // 3] + str(1 + i % 3),
                warm if test else bg,
                "#FFFFFF" if test else ink,
                8.5,
            )
    label(
        c, 182, 6, "Буквы обозначают порталы. Оранжевые страницы отложены для теста.", 8
    )


def budget(c, w, h):
    for j, (t, vals) in enumerate(
        [
            ("По одному", [12]),
            ("Пакетами по восемь", [0.24] * 15),
            ("Только спорные", [0.10, 0.10]),
        ]
    ):
        y = 130 - j * 49
        label(c, 3, y + 18, t, 9, ink, True, False)
        x = 3
        for v in vals:
            c.setFillColor(C(warm if j == 0 else teal))
            c.rect(x, y, 28 * v - 0.5, 12, 0, 1)
            x += v * 28
        label(c, x + 3, y + 2, f"{sum(vals):g} с", 8, ink, True, False)
    c.setDash(3, 2)
    line(c, 283, 17, 283, 156, ink, 1, False)
    c.setDash()
    label(c, 283, 5, "10 с", 8)


FIGS = {
    f"core{i}": (184, f)
    for i, f in enumerate(
        [facts, chars, trie, edit, intent, vite, crf, split, budget], 1
    )
}
