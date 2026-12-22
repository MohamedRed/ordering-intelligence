"""Full-bleed plates, charcoal and chartreuse identity."""

from functools import lru_cache

import skia as sk

from ink import WHITE, H, W, color, paint

linear = sk.SamplingOptions(sk.FilterMode.kLinear)
mipmap = sk.SamplingOptions(sk.FilterMode.kLinear, sk.MipmapMode.kLinear)
rect = sk.Rect.MakeWH(W, H)


@lru_cache(None)
def texture(name):
    return sk.Image.open("assets/" + name + ".png").withDefaultMipmaps()


def shade(c, points, cols, pos):
    c.drawPaint(sk.Paint(Shader=sk.GradientShader.MakeLinear(points, cols, pos)))


def cover(c, name, scale=1, angle=0):
    im = texture("art/" + name)
    c.save()
    c.translate(W / 2, H / 2)
    c.rotate(angle)
    q = max(W / im.width(), H / im.height()) * scale
    c.scale(q, q)
    c.drawImage(im, -im.width() / 2, -im.height() / 2, linear)
    c.restore()


def photo(c, name, x, y, w, h, focus=0.5, r=0):
    c.save()
    c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x, y, w, h), r, r), True)
    im = texture("art/" + name)
    q = max(w / im.width(), h / im.height())
    c.translate(x + (w - q * im.width()) * focus, y + (h - q * im.height()) * 0.5)
    c.scale(q, q)
    c.drawImage(im, 0, 0, mipmap)
    c.restore()


def mark(c, x, y, w, col):
    # A tilted O formed by the two sides of an order.
    c.save()
    c.translate(x, y)
    c.rotate(32)
    c.scale(w / 100, w / 100)
    for r in (38, 14):
        c.drawArc(sk.Rect.MakeXYWH(-r, -r, 2 * r, 2 * r), 0, 360, False, paint(col, 1, 16 if r == 38 else 11))
    c.restore()


def disc(c, x, y, d, angle=0):
    if d < 1:
        return
    im = texture("art/pizza")
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    shadow = paint("300600", 0.35)
    shadow.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, max(1, d * 0.037)))
    c.drawCircle(0, d * 0.037, d * 0.46, shadow)
    c.drawImageRect(im, sk.Rect.MakeXYWH(-d / 2, -d / 2, d, d), mipmap)
    c.restore()


def sprig(c, x, y, width, rot):
    if width < 1:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    im = texture("art/sprig")
    p = paint(WHITE)
    p.setImageFilter(
        sk.ImageFilters.DropShadow(
            width * 0.025, width * 0.034, width * 0.023, width * 0.023, color("2A140B", 0.62)
        )
    )
    c.drawImageRect(im, sk.Rect.MakeXYWH(-width / 2, -width / 2, width, width), mipmap, p)
    c.restore()


def avatar(c, index, x, y, r):
    im = texture("art/faces")
    w, h = im.width() / 2, im.height() / 2
    a, b = index % 2 * w, index // 2 * h
    area = sk.Rect.MakeXYWH(a + 0.045 * w, b + 0.045 * h, 0.91 * w, 0.91 * h)
    c.save()
    c.clipRRect(sk.RRect.MakeOval(sk.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r)), True)
    c.drawImageRect(im, area, sk.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), mipmap)
    c.restore()
