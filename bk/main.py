import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure the Gemini API
# Make sure to create a .env file in this directory with: GEMINI_API_KEY=your_key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI()

# Allow your frontend to talk to your backend safely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TranslationRequest(BaseModel):
    text: str
    source_lang: str
    target_lang: str

@app.post("/translate")
async def translate_text(request: TranslationRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
        
    try:
        # We use gemini-2.5-flash for lightning-fast text processing
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        prompt = (
            f"You are a professional translator. Translate the following text "
            f"from {request.source_lang} to {request.target_lang}. "
            f"Provide ONLY the final translation, no extra commentary or explanations.\n\n"
            f"Text: {request.text}"
        )
        
        response = model.generate_content(prompt)
        return {"translated_text": response.text.strip()}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)