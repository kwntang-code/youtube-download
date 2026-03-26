import os
import imageio_ffmpeg
import yt_dlp

# 自動取得隨套件安裝的 ffmpeg 執行檔路徑，免除手動安裝的麻煩
try:
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
except Exception as e:
    ffmpeg_path = "ffmpeg"  # fallback，若發生例外則嘗試依賴系統路徑

def download_video(url, output_dir="downloads", format_type="影片 (MP4)"):
    """
    負責執行下載的核心函數
    """
    # 確保儲存資料夾存在
    os.makedirs(output_dir, exist_ok=True)
    
    # yt-dlp 的基本設定檔
    ydl_opts = {
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'ffmpeg_location': ffmpeg_path,
        'nocheckcertificate': True,
        'noplaylist': True, # 預設只下載單一影片
    }
    
    if format_type == "音樂 (MP3)":
        # 如果使用者指定 MP3：下載最佳音質並用 ffmpeg 轉換
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:
        # 如果使用者指定 MP4：下載最佳影音並合併成 mp4
        ydl_opts.update({
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4'
        })
        
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # 擷取資訊並執行下載
            info = ydl.extract_info(url, download=True)
            
            # 推算下載完成後的預期檔名
            filename = ydl.prepare_filename(info)
            if format_type == "音樂 (MP3)":
                # yt-dlp 後處理會將副檔名改成 mp3
                filename = os.path.splitext(filename)[0] + ".mp3"
            else:
                filename = os.path.splitext(filename)[0] + ".mp4"
                
            return True, f"成功下載: {os.path.basename(filename)}"
            
    except Exception as e:
        return False, f"發生錯誤: {str(e)}"
