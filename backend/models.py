import io
from PIL import Image
import numpy as np

def _pil_to_bytes(img: Image.Image) -> bytes:
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()

# Stub image summarizer (replace with local ML model if needed)
def summarize_image_stub(img: Image.Image) -> str:
    return "This is a stub summary of the image."

# Stub image generator (placeholder, saves blank image)
def generate_image_stub(prompt: str) -> str:
    img = Image.new("RGB", (512, 512), color=(255, 255, 255))
    path = f"generated_{abs(hash(prompt))}.png"
    img.save(path)
    return path

def upscale_image_stub(img: Image.Image) -> Image.Image:
    w, h = img.size
    return img.resize((w*2, h*2), resample=Image.BICUBIC)

def outpaint_image_stub(img: Image.Image) -> Image.Image:
    new_img = Image.new("RGB", (img.width+200, img.height+200), (255,255,255))
    new_img.paste(img, (100,100))
    return new_img

def nlp_response_stub(text: str) -> str:
    return f"Stub NLP response for: {text}"
