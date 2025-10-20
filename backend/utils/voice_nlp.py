from ..models import nlp_response_stub

async def transcribe_audio(file):
    # offline placeholder: return file name as transcript
    return f"Audio transcription placeholder for {file.filename}"

async def nlp_response(text: str):
    response = nlp_response_stub(text)
    return response
