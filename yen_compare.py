from PIL import Image, ImageDraw, ImageFont, ImageChops
OLD, NEW = "/tmp/old-r.ttf", "/tmp/tern-src/lib/theme-geist/fonts/GeistVariable.ttf"
lab = ImageFont.truetype(NEW, 22)
def glyph(path):
    im = Image.new("L", (300, 320), 0); ImageDraw.Draw(im).text((40, 0), "¥", font=ImageFont.truetype(path, 280), fill=255); return im
a, b = glyph(OLD), glyph(NEW)
out = Image.new("RGB", (1000, 380), (40, 42, 48)); d = ImageDraw.Draw(out)
for x, im, t in [(20, a, "Before: Geist 1.800"), (350, b, "After: Geist 1.900")]:
    out.paste(Image.merge("RGB", (im, im, im)), (x, 50)); d.text((x, 14), t, font=lab, fill=(200, 200, 210))
# overlay: before red, after cyan, overlap white
ov = Image.merge("RGB", (a, b, b)); out.paste(ov, (680, 50))
d.text((680, 14), "Overlay: 1.800 red, 1.900 cyan", font=lab, fill=(200, 200, 210))
out.save("/tmp/yen-compare.png")
