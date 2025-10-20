# backend/app.py
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

# Relative imports from utils (utils is inside backend/)
from .utils.image_summarizer import summarize_image
from .utils.text_to_image import generate_image

app = FastAPI()

# Allow React frontend to call this backend
origins = ["http://localhost:3000", "http://127.0.0.1:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure generated images folder exists
GENERATED_DIR = os.path.join(os.path.dirname(__file__), "generated_images")
os.makedirs(GENERATED_DIR, exist_ok=True)

# Serve static files at /generated_images/...
app.mount("/generated_images", StaticFiles(directory=GENERATED_DIR), name="generated_images")

@app.get("/")
async def root():
    return {"message": "Backend is running!"}

@app.post("/image/summarize")
async def image_summarize(file: UploadFile = File(...)):
    """
    Accepts an uploaded image file and returns a text summary (simple local heuristic).
    """
    try:
        summary = await summarize_image(file)
        return {"summary": summary}
    except Exception as e:
        return {"error": str(e)}

@app.post("/text-to-image")
async def text_to_image(prompt: str = Form(...)):
    """
    Accepts a text prompt, creates a placeholder image saved to backend/generated_images,
    and returns the relative URL path that the frontend can fetch.
    """
    try:
        filename = await generate_image(prompt, out_dir=GENERATED_DIR)
        # Return the path relative to server root which frontend will fetch at http://localhost:8000/{path}
        return {"image_url": f"generated_images/{filename}"}
    except Exception as e:
        return {"error": str(e)}
