import yt_dlp

def extract_video_info(url):
    ydl_opts = {
        'format': 'best',
        'quiet': True,
        'no_warnings': True,
        'cachedir': False,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return {
            "title": info.get("title"),
            "url": info.get("url"), # Direct Download Link
            "thumbnail": info.get("thumbnail"),
            "source": info.get("extractor"),
            "duration": info.get("duration")
        }