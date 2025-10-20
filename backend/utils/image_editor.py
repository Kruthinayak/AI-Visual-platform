import io
from PIL import Image
from ..models import upscale_image_stub, outpaint_image_stub

async def upscale_image(file):
    img = Image.open(io.BytesIO(await file.read())).convert("RGB")
    upscaled = upscale_image_stub(img)
    path = f"upscaled_{file.filename}"
    upscaled.save(path)
    return path

async def outpaint_image(file):
    img = Image.open(io.BytesIO(await file.read()))
    outpainted = outpaint_image_stub(img)
    path = f"outpainted_{file.filename}"
    outpainted.save(path)
    return path
