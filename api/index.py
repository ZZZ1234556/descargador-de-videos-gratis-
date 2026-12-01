from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route('/api/download', methods=['POST'])
def download_video():
    try:
        data = request.get_json()
        if not data or 'url' not in data:
            return jsonify({'error': 'No se proporcionó ninguna URL'}), 400
            
        url = data.get('url')
        file_type = data.get('type', 'mp4')
        
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'format': 'best' if file_type == 'mp4' else 'bestaudio/best',
            # Evitar que falle por certificados o bloqueos simples
            'nocheckcertificate': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'video')
            thumbnail = info.get('thumbnail', '')
            download_url = info.get('url', '')
            
            if not download_url and 'formats' in info and len(info['formats']) > 0:
                download_url = info['formats'][-1].get('url', '')

        return jsonify({
            'success': True,
            'title': title,
            'download_url': download_url,
            'thumbnail': thumbnail,
            'type': file_type
        })
    except Exception as e:
        # Devuelve el error real de yt-dlp para saber si YouTube bloqueó la IP
        error_message = str(e)
        if "Sign in" in error_message or "bot" in error_message:
            error_message = "YouTube bloqueó la solicitud del servidor. Prueba con un enlace de TikTok o Instagram."
        return jsonify({'error': error_message}), 500

if __name__ == '__main__':
    app.run(debug=True)