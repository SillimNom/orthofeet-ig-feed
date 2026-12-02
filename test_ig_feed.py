import io

from PIL import Image

from ig_feed import WIDTH, pick_image_url, shrink

assert pick_image_url({"media_type": "VIDEO", "media_url": "v.mp4", "thumbnail_url": "t.jpg"}) == "t.jpg"
assert pick_image_url({"media_type": "IMAGE", "media_url": "i.jpg"}) == "i.jpg"
assert pick_image_url({"media_type": "CAROUSEL_ALBUM", "media_url": "c.jpg"}) == "c.jpg"
assert pick_image_url({"media_type": "IMAGE"}) is None


def make(w, h, mode="RGB"):
    out = io.BytesIO()
    Image.new(mode, (w, h), "red").save(out, "PNG")
    return out.getvalue()


big = Image.open(io.BytesIO(shrink(make(1080, 1440))))
assert big.format == "JPEG" and big.size == (WIDTH, 587)  # 가로 440, 4:5 비율 유지
small = Image.open(io.BytesIO(shrink(make(300, 400))))
assert small.format == "JPEG" and small.size == (300, 400)  # 확대 안 함
assert Image.open(io.BytesIO(shrink(make(1080, 1440, "RGBA")))).mode == "RGB"
print("ok")
