import yt_dlp
from secret import FFMPEG_PATH

ydl_opts = {
    'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
    'merge_output_format': 'mp4',
    'ffmpeg_location': FFMPEG_PATH,
    'outtmpl': '%(title)s.%(ext)s',
    'quiet': False,
    'noplaylist': True
}

video_url = 'https://www.youtube.com/watch?v=TWQHMugWALQ'

with yt_dlp.YoutubeDL(ydl_opts) as ydl: # pyright: ignore[reportArgumentType]
    ydl.download([video_url])
