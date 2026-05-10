from fastapi import FastAPI, HTTPException
from scraper import extract_video_info

app = FastAPI()

@app.get("/")
def home():
    return {"status": "API is online", "version": "1.0.0"}

@app.get("/download")
async def download(url: str):
    try:
        data = extract_video_info(url)
        return {"success": True, "data": data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error: {str(e)}")