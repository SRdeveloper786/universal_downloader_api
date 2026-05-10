from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware # Yeh line add karein
from scraper import extract_video_info

app = FastAPI()

# Yeh poora block add karein
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Is se RapidAPI ko access mil jayega
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "API is online"}

@app.get("/download")
async def download(url: str):
    try:
        data = extract_video_info(url)
        return {"success": True, "data": data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
