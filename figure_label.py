"""Place a caption inside the 366-point illustration frame."""

from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth


def draw_label(canvas, x, y, value, *, font, size, color, align):
    text = str(value)
    width = stringWidth(text, font, size)
    left = x - {"left": 0, "right": width, "center": width / 2}[align]
    assert 0 <= left and left + width <= 366, text
    canvas.setFont(font, size)
    canvas.setFillColor(HexColor(color))
    canvas.drawString(left, y, text)
