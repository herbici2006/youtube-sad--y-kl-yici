from flask import Flask, render_template, request, send_file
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
    
    # SERVER ÜÇÜN VACİB DƏYİŞİKLİK:
    # Faylları serverin icazə verdiyi yeganə qovluq olan "/tmp/" daxilinə yazırıq
    if secim == 'audio':
        filename = '%(title)s.m4a'
        ydl_opts = {
            'format': 'bestaudio[ext=m4a]/bestaudio',
            'outtmpl': os.path.join('/tmp', filename),
        }
    else:
        filename = '%(title)s.mp4'
        ydl_opts = {
            'format': 'ext=mp4/best',
            'outtmpl': os.path.join('/tmp', filename),
        }

    try:
        # Keş yaddaşını təmizləyirik
        with yt_dlp.YoutubeDL({'ext': 'mp4'}) as ydl:
            ydl.cache.remove()
            
        # Videonun serverə endirilməsi
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            # Yüklənən faylın serverdəki tam adını tapırıq
            actual_filename = ydl.prepare_filename(info)
            
        # BU HİSSƏ MÖHTƏŞƏMDİR:
        # Server videonu özünə yüklədikdən sonra bu əmrlə birbaşa 
        # istifadəçinin telefonuna və ya kompüterinə (Brauzerə) ötürür (Download başlayır)
        return send_file(actual_filename, as_attachment=True)
        
    except Exception as e:
        return f"Server daxili xətası ətraflı: {str(e)}"

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
