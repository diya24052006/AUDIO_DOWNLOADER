from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
import yt_dlp
import os

def index(request):
    return render(request, 'index.html')

@csrf_exempt
def download_audio(request):
    if request.method == 'POST':
        url = request.POST.get('url')
        if not url:
            return JsonResponse({'success': False, 'error': 'No URL provided'})

        # ✅ External download folder
        download_path = r'C:\Users\Dell\MusicDownloads'
        os.makedirs(download_path, exist_ok=True)

        ydl_opts = {
            'format': 'bestaudio/best',
            'ffmpeg_location': r'C:\ffmpeg\bin',  # ⚠️ Ensure this path is correct
            'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'quiet': True,
            'noplaylist': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            return JsonResponse({'success': True, 'message': 'Download complete!'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'})
