# PDF в макетах шаблона ЦУ для студентов: фон #141414, плашки #282828,
# текст #E6E6E6, радиус 20, зазор 20, один акцент из 2D-библиотеки.
from pathlib import Path

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "Презентация.pdf"
ART = ROOT / "illustrations"

FONTS = Path(r"c:\Users\kamau\Documents\CU\hackathon\zapovednik-hack\web\fonts")
INTER = Path(r"c:\Users\kamau\Documents\CU\2 курс\1 сем\Машинное обучение\решение\ПРОЕКТ\Неделя 15\tex\fonts")

pdfmetrics.registerFont(TTFont("Unb", str(FONTS / "Unbounded-SemiBold.ttf")))
pdfmetrics.registerFont(TTFont("UnbReg", str(FONTS / "Unbounded-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Inter", str(INTER / "Inter-Regular.ttf")))
pdfmetrics.registerFont(TTFont("InterMed", str(INTER / "Inter-Medium.ttf")))
pdfmetrics.registerFont(TTFont("InterBold", str(INTER / "Inter-Bold.ttf")))

W, H = 1920, 1080
BG = Color(0x14 / 255, 0x14 / 255, 0x14 / 255)
CARD = Color(0x28 / 255, 0x28 / 255, 0x28 / 255)
FG = Color(0xE6 / 255, 0xE6 / 255, 0xE6 / 255)
MUTED = Color(0xA3 / 255, 0xA3 / 255, 0xA3 / 255)
ACCENT = Color(0x2C / 255, 0xB9 / 255, 1)
MARGIN = 72
GAP = 20
RADIUS = 20


def top(y, h=0):
    return H - y - h


def wrap(text, font, size, width, tracking=0):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        extra = tracking * max(len(trial) - 1, 0)
        if pdfmetrics.stringWidth(trial, font, size) + extra <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text(c, s, font, size, x, y_top, color=FG, tracking=0):
    t = c.beginText(x, top(y_top, size))
    t.setFont(font, size)
    t.setFillColor(color)
    t.setCharSpace(tracking)
    t.textOut(s)
    c.drawText(t)


def paragraph(c, s, font, size, x, y_top, width, leading, color=FG, tracking=0):
    lines = wrap(s, font, size, width, tracking)
    y = y_top
    for line in lines:
        text(c, line, font, size, x, y, color, tracking)
        y += leading
    return y


def card(c, x, y, w, h):
    c.setFillColor(CARD)
    c.roundRect(x, top(y, h), w, h, RADIUS, fill=1, stroke=0)


def arrow(c, x, y_mid):
    c.setStrokeColor(ACCENT)
    c.setFillColor(ACCENT)
    c.setLineWidth(2)
    c.setLineCap(1)
    c.setLineJoin(1)
    c.line(x, y_mid, x + 28, y_mid)
    p = c.beginPath()
    p.moveTo(x + 18, y_mid + 7)
    p.lineTo(x + 30, y_mid)
    p.lineTo(x + 18, y_mid - 7)
    c.drawPath(p, stroke=0, fill=1)


def bullets(c, items, x, y, width):
    for item in items:
        arrow(c, x, top(y, 22) + 8)
        y = paragraph(c, item, "Inter", 26, x + 46, y, width - 46, 34)
        y += 28
    return y


def place_svg(c, name, x, y_top, box_w, box_h):
    drawing = svg2rlg(str(ART / name))
    sx = box_w / drawing.width
    sy = box_h / drawing.height
    scale = min(sx, sy)
    drawing.scale(scale, scale)
    dw = drawing.width * scale
    dh = drawing.height * scale
    renderPDF.draw(drawing, c, x + (box_w - dw) / 2, top(y_top, box_h) + (box_h - dh) / 2)


def mark(c, cx, cy, r):
    c.saveState()
    c.setFillColor(FG)
    p = c.beginPath()
    p.moveTo(cx, cy + r)
    p.lineTo(cx + r * 0.28, cy + r * 0.28)
    p.lineTo(cx + r, cy)
    p.lineTo(cx + r * 0.28, cy - r * 0.28)
    p.lineTo(cx, cy - r)
    p.lineTo(cx - r * 0.28, cy - r * 0.28)
    p.lineTo(cx - r, cy)
    p.lineTo(cx - r * 0.28, cy + r * 0.28)
    p.close()
    c.setFillColor(BG)
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(FG)
    for ang_x, ang_y in ((0, r), (r, 0), (0, -r), (-r, 0)):
        q = c.beginPath()
        q.moveTo(cx, cy)
        q.lineTo(cx + ang_x * 0.22 + ang_y * 0.22, cy + ang_y * 0.22 - ang_x * 0.22)
        q.lineTo(cx + ang_x, cy + ang_y)
        q.lineTo(cx + ang_x * 0.22 - ang_y * 0.22, cy + ang_y * 0.22 + ang_x * 0.22)
        q.close()
        c.drawPath(q, stroke=0, fill=1)
    c.restoreState()


def new_page(c):
    c.setFillColor(BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)


def slide_title(c):
    new_page(c)
    mark(c, 108, H - 118, 28)
    text(c, "ЦЕНТРАЛЬНЫЙ", "Unb", 22, 156, 92, FG, 1.2)
    text(c, "УНИВЕРСИТЕТ", "Unb", 22, 156, 124, FG, 1.2)
    text(c, "Тюнинг", "Unb", 78, 96, 280)
    text(c, "π0.5", "InterBold", 78, 96 + pdfmetrics.stringWidth("Тюнинг ", "Unb", 78), 280)
    text(c, "под один навык", "Unb", 78, 96, 380)
    text(c, "Новицкий, Борисов, Емельянов, Пятков, Лазарева", "Inter", 24, 96, 980, MUTED)
    date = "16–17 декабря 2026"
    text(c, date, "Inter", 24, W - MARGIN - pdfmetrics.stringWidth(date, "Inter", 24), 980, MUTED)
    place_svg(c, "2961.svg", 980, 430, 860, 340)


def slide_question(c):
    new_page(c)
    card(c, MARGIN, 80, W - 2 * MARGIN, H - 160)
    x = MARGIN + 64
    text(c, "ВОПРОС", "Unb", 20, x, 150, ACCENT, 1.4)
    text(c, "Прирост одного навыка", "Unb", 54, x, 210)
    text(c, "и сохранность остальных", "Unb", 54, x, 280)
    bullets(
        c,
        [
            "Цель сравнивается с исходной π0.5 до раундов.",
            "Остальные навыки в дообучение не попадают.",
            "Гипотеза снимается, если цель не выросла или остальные сели. Чисел пока нет.",
        ],
        x,
        400,
        900,
    )
    place_svg(c, "12.svg", 1180, 340, 560, 420)


def slide_round(c):
    new_page(c)
    text(c, "РАУНД", "Unb", 20, MARGIN, 72, ACCENT, 1.4)
    text(c, "Свои успешные эпизоды", "Unb", 54, MARGIN, 120)
    titles = ["База", "Свои успехи", "Снова оценка"]
    bodies = [
        "Исходная π0.5. Считаем целевой навык и короткий список других.",
        "Политика собирает эпизоды одного навыка. В градиент идут только успешные.",
        "После дообучения снова считаем цель и навыки, которые не учили.",
    ]
    y = 280
    h = 680
    inner = W - 2 * MARGIN
    cw = (inner - 2 * GAP) / 3
    for i, (title, body) in enumerate(zip(titles, bodies)):
        x = MARGIN + i * (cw + GAP)
        card(c, x, y, cw, h)
        text(c, f"0{i + 1}", "Unb", 20, x + 40, y + 48, ACCENT, 1.2)
        text(c, title, "Unb", 36, x + 40, y + 110)
        paragraph(c, body, "Inter", 26, x + 40, y + 200, cw - 80, 36)


def slide_check(c):
    new_page(c)
    left_w = 760
    right_w = W - 2 * MARGIN - GAP - left_w
    y, h = 80, H - 160
    card(c, MARGIN, y, left_w, h)
    card(c, MARGIN + left_w + GAP, y, right_w, h)
    text(c, "МЕТРИКА", "Unb", 20, MARGIN + 48, 150, ACCENT, 1.4)
    text(c, "S = Nok / N", "Unb", 48, MARGIN + 48, 220)
    paragraph(
        c,
        "Две доли на общих стартах: целевой навык и остальные. Считаются до раундов и после последнего законченного. Пороги называются до запуска.",
        "Inter",
        26,
        MARGIN + 48,
        340,
        left_w - 96,
        36,
    )
    rx = MARGIN + left_w + GAP + 48
    text(c, "НЕ ЗАФИКСИРОВАНО", "Unb", 20, rx, 150, ACCENT, 1.4)
    bullets(
        c,
        [
            "Какой навык и какая среда.",
            "Сколько раундов и что считать успехом эпизода.",
            "Какие навыки держать в контроле и влезет ли дообучение в спринт.",
        ],
        rx,
        240,
        right_w - 96,
    )


def slide_team(c):
    new_page(c)
    text(c, "СТОЛ 02", "Unb", 20, MARGIN, 72, ACCENT, 1.4)
    text(c, "Команда", "Unb", 54, MARGIN, 120)
    names = [
        ("Новицкий", "Никита"),
        ("Борисов", "Никита"),
        ("Емельянов", "Илья"),
        ("Пятков", "Сергей"),
        ("Лазарева", "Любовь"),
    ]
    y, h = 280, 420
    inner = W - 2 * MARGIN
    cw = (inner - 4 * GAP) / 5
    for i, (last, first) in enumerate(names):
        x = MARGIN + i * (cw + GAP)
        card(c, x, y, cw, h)
        text(c, last, "Unb", 28, x + 28, y + 48)
        text(c, first, "Inter", 24, x + 28, y + 100, MUTED)
    card(c, MARGIN, 740, W - 2 * MARGIN, 240)
    text(c, "ЭКСПЕРТ", "Unb", 20, MARGIN + 48, 790, ACCENT, 1.4)
    text(c, "Староверов Алексей Витальевич", "Unb", 36, MARGIN + 48, 850)
    text(c, "RL и управление агентами в интерактивных средах", "Inter", 24, MARGIN + 48, 910, MUTED)


def main():
    c = canvas.Canvas(str(OUT), pagesize=(W, H))
    c.setTitle("САПФИР, стол 02. Тюнинг π0.5 под один навык")
    for i, slide in enumerate((slide_title, slide_question, slide_round, slide_check, slide_team)):
        slide(c)
        if i < 4:
            c.showPage()
    c.save()
    print(OUT)


if __name__ == "__main__":
    main()
