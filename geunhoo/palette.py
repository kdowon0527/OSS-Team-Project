"""Image-to-Palette: image analysis and practical slide color suggestions."""
from __future__ import annotations

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return "#" + "".join(f"{int(v):02X}" for v in rgb)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    channels = np.array(rgb, dtype=float) / 255.0
    linear = np.where(channels <= .04045, channels / 12.92, ((channels + .055) / 1.055) ** 2.4)
    return float(np.dot(linear, [.2126, .7152, .0722]))


def contrast_ratio(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    x, y = sorted((relative_luminance(a), relative_luminance(b)), reverse=True)
    return (x + .05) / (y + .05)


def best_text_color(bg: tuple[int, int, int]) -> tuple[int, int, int]:
    black, white = (25, 29, 35), (255, 255, 255)
    return black if contrast_ratio(bg, black) >= contrast_ratio(bg, white) else white


def analyze(image: Image.Image, count: int = 5, seed: int = 7) -> dict:
    """Extract five representative colors using OpenCV k-means clustering.

    Color shares are approximate sample-cluster proportions, not exact pixel frequencies.
    """
    if count < 1 or count > 10:
        raise ValueError("count must be between 1 and 10")
    src = np.asarray(image.convert("RGB"))
    height, width = src.shape[:2]
    # Avoid spending memory/time on huge pictures.
    scale = min(1.0, 480 / max(height, width))
    if scale < 1:
        src = cv2.resize(src, (max(1, round(width * scale)), max(1, round(height * scale))), interpolation=cv2.INTER_AREA)
    pixels = src.reshape(-1, 3)
    rng = np.random.default_rng(seed)
    if len(pixels) > 16000:
        pixels = pixels[rng.choice(len(pixels), 16000, replace=False)]
    unique = np.unique(pixels, axis=0)
    k = min(count, len(unique))
    cv2.setRNGSeed(seed)
    _, labels, centers = cv2.kmeans(
        pixels.astype(np.float32), k, None,
        (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 35, .25),
        8, cv2.KMEANS_PP_CENTERS,
    )
    sizes = np.bincount(labels.ravel(), minlength=k)
    order = np.argsort(-sizes, kind="stable")
    colors = [tuple(map(int, np.clip(np.rint(centers[i]), 0, 255))) for i in order]
    shares = [round(100 * int(sizes[i]) / len(pixels), 1) for i in order]
    # A natural photo may have fewer than five distinct colors; don't fabricate new hues.
    colors_and_shares = [{"rgb": c, "hex": rgb_to_hex(c), "share": share} for c, share in zip(colors, shares)]
    brightness = float(np.mean(cv2.cvtColor(src, cv2.COLOR_RGB2GRAY)))
    if brightness < 85:
        brightness_label = "어두운 사진"
    elif brightness > 175:
        brightness_label = "밝은 사진"
    else:
        brightness_label = "중간 밝기"
    return {"colors": colors_and_shares, "brightness": round(brightness, 1), "brightness_label": brightness_label, "dimensions": (width, height)}


def recommend_roles(result: dict) -> dict:
    """Simple explainable heuristic; not an aesthetic AI evaluation.

    Choose lighter swatch as background; use highest-contrast extracted swatch
    when practical, otherwise use accessible near-black/white text.
    """
    colors = [x["rgb"] for x in result["colors"]]
    bg = max(colors, key=relative_luminance)
    extracted_text = max(colors, key=lambda c: contrast_ratio(bg, c))
    text = extracted_text if contrast_ratio(bg, extracted_text) >= 4.5 else best_text_color(bg)
    candidates = [c for c in colors if c != bg and c != text]
    accent = max(candidates, key=lambda c: (abs(relative_luminance(c) - relative_luminance(bg)), sum(max(c)-min(c) for _ in [0]))) if candidates else colors[0]
    return {"background": bg, "title": text, "accent": accent,
            "title_contrast": round(contrast_ratio(bg, text), 2),
            "accent_text": best_text_color(accent)}


def make_preview(result: dict, roles: dict) -> Image.Image:
    """Generate a simple presentation mockup with the recommended colors."""
    bg, title, accent = (roles[k] for k in ("background", "title", "accent"))
    im = Image.new("RGB", (1000, 562), bg)
    d = ImageDraw.Draw(im)
    try:
        fontfile = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        heading = ImageFont.truetype(fontfile, 51)
        body = ImageFont.truetype(fontfile, 23)
        small = ImageFont.truetype(fontfile, 19)
    except OSError:
        heading = body = small = ImageFont.load_default()
    d.text((65, 92), "YOUR PRESENTATION", fill=title, font=heading)
    d.text((68, 175), "A color theme inspired by your photo", fill=title, font=body)
    d.rounded_rectangle((65, 275, 935, 410), radius=20, fill=accent)
    d.text((95, 319), "Highlight your key message", fill=roles["accent_text"], font=body)
    d.text((66, 485), "Image to Palette  |  Design color preview", fill=title, font=small)
    return im


def make_palette_card(image: Image.Image, result: dict) -> Image.Image:
    original = image.convert("RGB")
    thumb = original.copy()
    thumb.thumbnail((850, 460))
    output = Image.new("RGB", (900, 690), "#FFFFFF")
    output.paste(thumb, ((900 - thumb.width) // 2, (475 - thumb.height) // 2))
    d = ImageDraw.Draw(output)
    colors = result["colors"]
    n = len(colors)
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
    except OSError:
        f = ImageFont.load_default()
    for i, swatch in enumerate(colors):
        left = int(i * 900 / n)
        right = int((i + 1) * 900 / n)
        d.rectangle((left, 485, right, 620), fill=swatch["rgb"])
        d.text((left + 12, 635), swatch["hex"], fill="#20242A", font=f)
    return output
