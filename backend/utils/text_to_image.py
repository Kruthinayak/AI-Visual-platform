# backend/utils/text_to_image.py
from PIL import Image, ImageDraw, ImageFont
import os
import hashlib
import textwrap

async def generate_image(prompt: str, out_dir: str):
    """
    Create a placeholder image containing the prompt text.
    Saves into out_dir and returns filename.
    """
    # Make a deterministic filename from the prompt
    h = hashlib.sha1(prompt.encode("utf-8")).hexdigest()[:12]
    filename = f"gen_{h}.png"
    path = os.path.join(out_dir, filename)

    # If already exists, return it
    if os.path.exists(path):
        return filename

    # Create image
    W, H = 768, 512
    img = Image.new("RGB", (W, H), color=(240, 240, 240))
    draw = ImageDraw.Draw(img)

    # draw a simple gradient box
    for i in range(H):
        shade = int(240 - (i / H) * 60)
        draw.line([(0, i), (W, i)], fill=(shade, shade, shade))

    # Put the prompt text in the image, wrapped
    try:
        # Try to use a reasonably sized system font
        font = ImageFont.truetype("arial.ttf", size=24)
    except Exception:
        font = ImageFont.load_default()

    margin = 40
    max_width = W - margin * 2
    lines = textwrap.wrap(prompt, width=40)
    y = 40
    for line in lines:
        draw.text((margin, y), line, fill=(10, 10, 10), font=font)
        y += 28

    # Add small footer text
    footer = "Placeholder generated image — replace with a real model later"
    draw.text((margin, H - 32), footer, fill=(80, 80, 80), font=font)

    # Save
    img.save(path)
    return filename
