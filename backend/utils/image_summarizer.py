# backend/utils/image_summarizer.py
from PIL import Image
import io
import numpy as np
from collections import Counter
import math

async def summarize_image(file):
    """
    Lightweight local summarizer:
    - reads image bytes
    - returns a short human readable summary mentioning dimensions, orientation,
      dominant color name (approx), and a naive complexity hint.
    This is deterministic and runs offline.
    """
    contents = await file.read()
    img = Image.open(io.BytesIO(contents)).convert("RGB")
    w, h = img.size

    # orientation
    orientation = "landscape" if w > h else "portrait" if h > w else "square"

    # compute dominant color (quantize to reduce noise)
    small = img.resize((64, 64))
    arr = np.array(small).reshape(-1, 3)
    # round colors to bins
    bins = (arr // 32) * 32
    tuples = [tuple(c) for c in bins]
    most_common = Counter(tuples).most_common(1)[0][0]  # (r,g,b)

    # convert to human friendly name (very rough)
    r, g, b = most_common
    if r > g and r > b:
        color_name = "reddish"
    elif g > r and g > b:
        color_name = "greenish"
    elif b > r and b > g:
        color_name = "bluish"
    else:
        color_name = "neutral-toned"

    # image complexity: edge count using simple grayscale gradient approximation
    gray = np.array(img.convert("L").resize((128, 128)), dtype=np.int32)
    gx = np.abs(np.diff(gray, axis=1)).sum()
    gy = np.abs(np.diff(gray, axis=0)).sum()
    edge_score = (gx + gy) / (128 * 128)
    if edge_score < 10:
        complexity = "simple / low texture"
    elif edge_score < 40:
        complexity = "moderately detailed"
    else:
        complexity = "highly detailed / busy"

    summary = (
        f"Image uploaded successfully. Dimensions: {w}x{h}px ({orientation}). "
        f"Dominant color tone: {color_name}. Overall: {complexity}."
    )
    return summary
