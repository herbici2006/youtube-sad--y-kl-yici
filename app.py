from flask import Flask, render_template, request
import yt_dlp
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    video_url = request.form.get('url')
    secim = request.form.get('format')
    
    # Həm öz kompüterinizdə, həm də gələcəkdə serverdə işləməsi üçün 
    # faylları birbaşa proqramın işlədiyi ana qovluğa yükləyirik
    outtmpl = '%(title)s.%(ext)s'

    if secim == 'audio':
        # FFmpeg tələb etməyən, YouTube-un ən təmiz hazır səs formatı
        ydl_opts = {
            'format': 'bestaudio[ext=m4a]/bestaudio',
            'outtmpl': outtmpl,
        }
    else:
        # FFmpeg tələb etməyən, daxilində görüntüsü və səsi hazır birləşmiş ən yaxşı MP4
        ydl_opts = {
            'format': 'ext=mp4/best',
            'outtmpl': outtmpl,
        }

    try:
        # Keş yaddaşını təmizləyirik ki, YouTube bloklamasın
        with yt_dlp.YoutubeDL({'ext': 'mp4'}) as ydl:
            ydl.cache.remove()
            
        # Əsas yükləmə prosesi
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])
        return "Uğurla yüklənildi! Fayl layihə qovluğunuza yerləşdirildi."
    except Exception as e:
        return f"Xəta baş verdi: {str(e)}"

if __name__ == '__main__':
    # Həm öz kompüteriniz, həm də real server portu üçün uyğunlaşdırılmış sonluq
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)