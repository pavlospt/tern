from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
FALLBACK = "/tmp/tern-src/lib/theme-geist/fonts/web/Inter-Fallback.ttf"
TEXT = "μέσω · ευρωπαϊκής · γνωρίζει · ζώνης   ω U+03C9   Ω U+03A9   ¥ U+00A5"
def render(geist, label, out):
    cmap = TTFont(geist).getBestCmap()
    g, f = ImageFont.truetype(geist, 40), ImageFont.truetype(FALLBACK, 40)
    small = ImageFont.truetype("/tmp/tern-src/lib/theme-geist/fonts/GeistVariable.ttf", 22)
    img = Image.new("RGB", (1500, 130), (40, 42, 48)); d = ImageDraw.Draw(img)
    d.text((24, 14), label, font=small, fill=(170, 175, 185))
    x = 24
    for ch in TEXT:
        font = g if ord(ch) in cmap or ch == " " else f
        d.text((x, 58), ch, font=font, fill=(235, 235, 240)); x += d.textlength(ch, font=font)
    img.save(out)
render("/tmp/old-r.ttf", "Before: Tern's bundled Geist 1.800 maps U+03C9 to its capital Omega glyph", "/tmp/omega-before.png")
render("/tmp/tern-src/lib/theme-geist/fonts/GeistVariable.ttf", "After: Geist 1.900 from vercel/geist-font v1.10.0 (U+03C9 falls back to a font with lowercase omega)", "/tmp/omega-after.png")
