import yt_dlp

def extract_video_info(url):
    # Sirf Instagram aur TikTok ko allow karne ke liye check
    if not any(domain in url for domain in ['instagram.com', 'tiktok.com']):
        raise Exception("Currently only Instagram and TikTok are supported.")

    ydl_opts = {
        'format': 'best',
        'quiet': True,
        'no_warnings': True,
        'cachedir': False,
        'nocheckcertificate': True,
        'add_header': [
            'User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        ]
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return {
            "title": info.get("title", "No Title"),
            "url": info.get("url"),
            "thumbnail": info.get("thumbnail"),
            "source": info.get("extractor"),
            "duration": info.get("duration")
        }
