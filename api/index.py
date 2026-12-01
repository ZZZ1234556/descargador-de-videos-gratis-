from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route('/api/download', methods=['POST'])
def download_video():
    data = request.get_json()
    url = data.get('url')
    file_type = data.get('type', 'mp4') # 'mp4' o 'mp3'
    
    if not url:
        return jsonify({'error': 'No se proporcionó ninguna URL'}), 400

    # Configurar yt-dlp según el formato elegido
    if file_type == 'mp3':
        ydl_opts = {
            'format': 'bestaudio/best',
            'quiet': True,
            'no_warnings': True,
        }
    else:
        ydl_opts = {
            'format': 'best',
            'quiet': True,
            'no_warnings': True,
        }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = yt_dlp.YoutubeDL({'quiet': True}).extract_info(url, download=False)
            title = info.get('title', 'video')
            thumbnail = info.get('thumbnail')
            
            # Extraer la URL específica para el formato solicitado
            if file_type == 'mp3':
                # Buscamos un stream de audio o el mejor enlace disponible
                formats = info.get('formats', [])
                audio_formats = [f for f in formats if f.get('acodec') != 'none' and f.get('vcodec') == 'none']
                download_url = audio_formats[-1]['url'] if audio_formats else info.get('url')
            else:
                download_url = info.get('url')
            
            return jsonify({
                'success': True,
                'title': title,
                'download_url': download_url,
                'thumbnail': thumbnail,
                'type': file_type
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
