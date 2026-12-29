"""Build the standalone Russian NLU volume from the shared handbook and new chapters."""

from pathlib import Path
import os, re, runpy, json
import book_lib as b
from reportlab.platypus import (
    BaseDocTemplate,
    PageTemplate,
    Frame,
    PageBreak,
    Spacer,
    Paragraph,
    CondPageBreak,
    Flowable,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor as C
from reportlab.lib.utils import simpleSplit
from reportlab.platypus.tableofcontents import TableOfContents

BASE = Path(__file__).resolve().parent
os.chdir(BASE)
W, H, M = 468, 666, 51
CW = 366
b.CW = CW
ink = C("#102238")
jade = C("#00685C")
orange = C("#FF824E")
ivory = C("#F7F5EC")
b.S["p"] = b.st("body", "R", 10.35, ink, 15.75, 0, 8)
b.S["code"] = b.st("listing", "M", 7.6, ink, 10.5)
b.S["h2"] = b.st("h2", "B", 14.4, jade, 18.3, 13, 7, keepWithNext=True)
b.S["h3"] = b.st("h3", "B", 11.2, ink, 14.8, 8, 5, keepWithNext=True)
b.S["cap"] = b.st("cap", "I", 8.4, ink, 11.6, 5, 10)
b.LINKS = True
parts = [
    (
        1,
        "От текста к решению",
        "Какие сведения сохранились при копировании страницы? Как объяснить вывод и понять, в какой момент пора позвать человека?",
        "#00695C",
    ),
    (
        10,
        "Как устроен язык",
        "Что меняется на пути от частей слова к связям между предложениями? Где заканчивается синтаксис и начинается интерпретация?",
        "#304A9B",
    ),
    (
        19,
        "Как учатся модели",
        "Откуда берутся признаки и оценки классов? Как выбирать архитектуру, когда данных мало, а цена ошибки велика?",
        "#85422F",
    ),
    (
        28,
        "Язык в продукте",
        "Как перейти от реплики к действию в календаре, редакторе и системе задач? Какие ошибки замечает только пользователь?",
        "#6C3987",
    ),
    (
        37,
        "Инженерия ошибок",
        "Как найти и устранить систематическую ошибку? Разберём методы, которые пригодятся после первого запуска.",
        "#015679",
    ),
]
first = [
    ("От текста к фактам", "Почему совпадающие суммы могут скрывать ошибку"),
    ("Что теряется при копировании", "Кодировки, координаты и границы токенов"),
    ("Поиск тысяч фраз за проход", "Бор и автомат Ахо — Корасик"),
    ("Опечатки и проверка полей", "Триграммы, Левенштейн и путь правок"),
    ("Намерения и аргументы", "От TF-IDF до контекстных энкодеров"),
    ("Как работает Витерби", "Динамическое программирование на словах"),
    ("Как обучить CRF", "Функция потерь, градиенты и учебный эксперимент"),
    ("Как проверять понимание", "Разметка, сравнение методов и цена ошибки"),
    ("Каскад под нагрузкой", "Бюджет времени, вызовы инструментов и проверка ответа"),
]
chapters = {}
for n, (title, sub) in enumerate(first, 1):
    s = Path(f"chapters/{34 + n}-nlu.txt").read_text()
    s = (
        s.replace(
            "В главе 9 мы помещали текст", "В главе 21 мы научимся помещать текст"
        )
        .replace(
            "В главе 33 каскад выбирал",
            "В проекте из «Настольной книги ИИ-инженера» каскад выбирал",
        )
        .replace("главы 40", "главы 6")
        .replace("главе 40", "главе 6")
    )
    chapters[n] = (title, sub, s)
figs = {}
for folder in ["foundation", "linguistics", "models", "products", "engineering"]:
    for f in sorted(Path(folder).glob("[0-9][0-9].txt")):
        title, sub, s = f.read_text().split("\n", 2)
        chapters[int(f.stem)] = (title, sub, s)
    py = Path(folder) / "figures.py"
    if py.exists():
        for name, (h, fn) in runpy.run_path(str(py))["FIGS"].items():
            assert name not in figs

            def draw(c, w, height, fn=fn):
                c.saveState()
                fn(c, w, height)
                c.restoreState()

            figs[name] = b.Fig(h, draw)
if Path("foundation/insert.json").exists():
    for n, placements in json.loads(Path("foundation/insert.json").read_text()).items():
        title, sub, s = chapters[int(n)]
        for before, line in placements.items():
            assert before in s, before
            s = s.replace(before, line + "\n\n" + before, 1)
        chapters[int(n)] = (title, sub, s)
assert sorted(chapters) == list(range(1, 43))
assert len(figs) == 42
assert all(
    len(re.findall(r"^@fig ", body, re.M)) == 1 for _, _, body in chapters.values()
)


def put(c, x, y, t, font="R", size=10, color=ink, limit=366):
    while pdfmetrics.stringWidth(t, font, size) > limit:
        size -= 0.2
    c.setFillColor(color)
    c.setFont(font, size)
    c.drawString(x, y, t)


def rect(c, x, y, w, h, color, r=0):
    c.setFillColor(color)
    c.roundRect(x, y, w, h, r, stroke=0, fill=1)


def cover(c, doc):
    doc.section = "Понимание текста"
    doc.chapter = "Введение"
    doc.accent = jade
    rect(c, 0, 0, W, H, ink)
    put(c, M, 608, "БИБЛИОТЕКА  /  ИИ-ИНЖЕНЕР", "B", 10, C("#83E3CE"))
    put(c, M - 3, 507, "NLU", "B", 93, ivory)
    put(c, M, 462, "Как машина", "B", 33, ivory)
    put(c, M, 423, "понимает текст", "B", 33, ivory)
    put(c, M, 386, "От пропущенной буквы до решения в продукте", "R", 12, C("#BFDADC"))
    # A trellis encodes competing paths. The winning path is the cover motif.
    yy = [173, 250, 195, 291, 220, 260, 187]
    for i in range(6):
        x = M + 60 * i
        for y in [155, 220, 285]:
            for t in [155, 220, 285]:
                c.setStrokeColor(C("#2C4A65"))
                c.setLineWidth(0.65)
                c.line(x, y, x + 60, t)
        c.setLineWidth(3)
        c.setStrokeColor(orange)
        c.line(x, yy[i], x + 60, yy[i + 1])
    for i, y in enumerate(yy):
        x = M + 60 * i
        for t in [155, 220, 285]:
            c.setFillColor(C("#57828F"))
            c.circle(x, t, 4, stroke=0, fill=1)
        c.setFillColor(orange)
        c.circle(x, y, 7, stroke=0, fill=1)
        put(c, x - 5, y + 16, "ВИТЕРБИ"[i], "B", 12, ivory)
    put(c, M, 70, "Alex Mextner", "B", 14, ivory)
    put(c, M, 48, "Декабрь 2026   /   Русское издание", "R", 9, C("#99CFC3"))


def page(c, d):
    c.saveState()
    col = getattr(d, "accent", jade)
    rect(c, 0, H - 6, W, 6, col)
    put(
        c,
        M,
        H - 33,
        "NLU   /   " + getattr(d, "section", "Понимание текста"),
        "B",
        8,
        col,
        295,
    )
    put(c, W - M - 29, H - 33, "КАРТА", "B", 8, col)
    c.linkRect(
        "", "contents", (W - M - 43, H - 44, W - M + 3, H - 19), relative=0, thickness=0
    )
    put(c, M, 24, getattr(d, "chapter", "От текста к решению"), "R", 8, ink, 310)
    put(c, W - M - 18, 23, str(d.page), "B", 9, col)
    c.restoreState()


class Book(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, b.Anchor):
            if f.lvl == 0:
                self.section = f.t
                self.chapter = f.t
                self.accent = C(next((t[3] for t in parts if t[1] in f.t), "#00695C"))
            if f.lvl == 1:
                self.chapter = f.t
            if f.lvl < 2:
                self.notify("TOCEntry", (f.lvl, f.t, self.page, f.key))


class Mark(Flowable):
    def wrap(self, w, h):
        return 0, 0

    def draw(self):
        self.canv.bookmarkPage("contents")


class Splash(Flowable):
    def __init__(self, i, ids):
        super().__init__()
        self.i = i
        self.ids = ids

    def wrap(self, w, h):
        return CW, 542

    def draw(self):
        c = self.canv
        i = self.i
        _, title, why, color = parts[i]
        rect(c, -11, 3, 388, 537, C(color), 14)
        put(c, 15, 503, "ЧАСТЬ    " + str(i + 1).zfill(2), "B", 10, ivory)
        put(c, 15, 465, title, "B", 23, ivory, 335)
        for j, s in enumerate(simpleSplit(why, "R", 11, 325)):
            put(c, 15, 434 - j * 16, s, "R", 11, ivory)
        for j, k in enumerate(self.ids):
            y = 353 - j * 36
            rect(c, 14, y - 8, 334, 29, ivory, 4)
            put(c, 22, y + 2, f"{k:02d}", "B", 9, C(color))
            put(c, 45, y + 2, chapters[k][0], "B", 10, ink, 297)
            c.linkRect("", f"ch{k}", (14, y - 8, 348, y + 21), relative=1, thickness=0)


class Banner(Flowable):
    def __init__(self, k, color):
        super().__init__()
        self.k = k
        self.color = color

    def wrap(self, w, h):
        return CW, 96

    def draw(self):
        c = self.canv
        k = self.k
        color = C(self.color)
        rect(c, 0, 12, CW, 84, color, 8)
        put(c, 12, 77, "ГЛАВА    " + str(k).zfill(2), "B", 8.4, ivory)
        put(c, 12, 49, chapters[k][0], "B", 19, ivory, 341)
        put(c, 12, 26, chapters[k][1], "R", 9.2, ivory, 341)


def build():
    from reportlab.platypus import NextPageTemplate

    toc = TableOfContents()
    toc.levelStyles = [
        b.st("section", "B", 12, jade, 16, 7, 4),
        b.st("entry", "R", 10, ink, 13, 0, 2, leftIndent=9),
    ]
    story = [
        NextPageTemplate("reading"),
        Spacer(1, 50),
        PageBreak(),
        Mark(),
        Paragraph("Карта книги", b.S["h2"]),
        toc,
    ]
    if Path("preface.txt").exists():
        story.extend(
            [
                PageBreak(),
                b.Anchor("Как читать книгу", 0),
                *b.parse(Path("preface.txt").read_text(), figs),
            ]
        )
    for group, (k, title, why, color) in enumerate(parts):
        ids = sorted(j for j in chapters if k <= j < k + 9)
        if not ids:
            continue
        story.extend(
            [
                PageBreak(),
                b.Anchor(str(group + 1) + ". " + title, 0),
                Splash(group, ids),
            ]
        )
        for j in ids:
            title, sub, s = chapters[j]
            print(j, title, flush=True)
            story.extend([PageBreak(), b.Anchor(f"{j}. {title}", 1), Banner(j, color)])
            b.NS.clear()
            rows = b.parse(s, figs)
            for x in rows:
                if isinstance(x, b.Anchor):
                    story.append(CondPageBreak(89))
                    x.lvl = 2
                story.append(x)
    if Path("sources.txt").exists():
        story.extend(
            [
                PageBreak(),
                b.Anchor("Куда читать дальше", 0),
                *b.parse(Path("sources.txt").read_text(), figs),
            ]
        )
        for folder, topic in zip(
            ("linguistics", "models", "products"), ("Язык", "Модели", "Приложения")
        ):
            story.extend(
                b.parse(
                    "### " + topic + "\n\n" + Path(folder, "reading.txt").read_text(),
                    figs,
                )
            )
    doc = Book(
        "nlu-ru.pdf",
        pagesize=(W, H),
        title="NLU. Как машина понимает текст",
        author="Alex Mextner",
        allowSplitting=1,
    )
    doc.addPageTemplates(
        [
            PageTemplate("cover", [Frame(0, 0, W, H)], onPage=cover),
            PageTemplate(
                "reading", [Frame(M, 43, CW, H - 94, 0, 0, 0, 0)], onPageEnd=page
            ),
        ]
    )
    doc.multiBuild(story)
    assert doc.page >= 300
    print("Executed listings", len(b.OUT))
    print("Pages", doc.page, "Chapters", len(chapters), "Figures", len(figs))


if __name__ == "__main__":
    build()
